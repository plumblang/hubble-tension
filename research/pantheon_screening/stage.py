"""Stage the same masks and independent outward coefficient bounds for Plumb."""

import csv
from fractions import Fraction as F
import json
from pathlib import Path
import shutil
from string import Template

from astropy.io import fits
import numpy as np

from calibrators import HERE


def axis(folder, name, labels, role, unit="mag"):
    items = [dict(id=tag, role=role, unit=unit, coordinate="") for tag in labels]
    doc = dict(schema_version="plumb.axis_manifest/v1", id=name, items=items)
    (folder / f"{name}.json").write_text(json.dumps(doc, separators=(",", ":")) + "\n")


def outward(value):
    denominator = 10**14
    lo = value * denominator // 1
    result = tuple(f"{k / denominator:.14f}" for k in (lo, lo + 1))
    if not F(result[0]) <= value <= F(result[1]):
        raise ValueError("inward rounding")
    return result


def stage(work: Path, data, estimates, alternative=False):
    work.mkdir(parents=True)
    folder = work / "data"
    folder.mkdir()
    y, cov, _, indices, _, rows, selected = data
    shutil.copyfile(
        HERE.parent / "stellar_environment/field.plumb.in", work / "field.plumb"
    )
    if alternative:
        shutil.copyfile(HERE / "alternative.plumb.in", work / "limits.plumb")
    else:
        for key in ["limits", "models"]:
            shutil.copyfile(HERE / f"{key}.plumb.in", work / f"{key}.plumb")
    axis(folder, "proxies", [r[0] for r in rows], "proxy.field", "Dimensionless")
    with (folder / "proxies.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "low", "mw", "lmc", "maser", "keep"])
        writer.writerows(rows)
    cases = [k for k in estimates if k not in {"full", "common"}]
    axis(folder, "limits", cases, "control.mask", "Dimensionless")
    with (folder / "limits.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "d_lo", "d_hi", "v_lo", "v_hi"])
        full = estimates["full"]
        for key in cases:
            fit = estimates[key]
            writer.writerow(
                [
                    key,
                    *outward(full.mean - fit.mean),
                    *outward(fit.variance - full.variance),
                ]
            )
    axis(folder, "parameter", ["host_intercept"], "control.intercept")
    template = Template((HERE / "fit.plumb.in").read_text())
    for name, keep in selected.items():
        labels = [f"pp_{i:04d}" for i in indices[keep]]
        axis(folder, name + "_rows", labels, "control.equation")
        for letter, values in [
            ("y", y[keep]),
            ("design", np.ones((1, len(keep)))),
            ("cov", cov[np.ix_(keep, keep)]),
        ]:
            fits.writeto(
                folder / f"{name}_{letter}.fits", np.asarray(values, dtype=">f8")
            )
        (work / f"{name}.plumb").write_text(
            template.substitute(
                mask=name,
                n=len(keep),
                module="import limits\n" if alternative else "",
                premise=", regime.alternative_covariance" if alternative else "",
            )
        )
