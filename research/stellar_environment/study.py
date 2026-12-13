"""Verify the R22 host controls, the 17 fitted magnitudes and their common covariance."""

import argparse
import csv
from fractions import Fraction
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
from string import Template
import sys

import numpy as np
from astropy.io import fits

from dual import refine, verify_brightening
from power_bounds import verify_power
from projection import HERE, inputs, summarize
from run import DEFAULT_SOURCE, SOURCES, execute, receipt, use_data


def prepare(source, directory, work, data):
    work.mkdir(parents=True)
    for name, sha in SOURCES.items():
        text = (source / "reductions" / "shoes_r22" / name).read_bytes()
        if hashlib.sha256(text).hexdigest() != sha:
            raise ValueError(f"{name} differs from Plumb 4c304336")
        (work / name).write_bytes(text)
    subprocess.run([sys.executable, "-I", work / "prepare.py", directory], check=True)
    shutil.copyfile(HERE / "field.plumb.in", work / "field.plumb")
    folder = work / "data"
    y, x, cov, _, _, rows, selected = data
    items = [
        dict(id=row[0], role="proxy.field", unit="Dimensionless", coordinate="")
        for row in rows
    ]
    doc = dict(schema_version="plumb.axis_manifest/v1", id="proxies", items=items)
    (folder / "proxies.json").write_text(json.dumps(doc, separators=(",", ":")) + "\n")
    with (folder / "proxies.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "low", "mw", "lmc", "maser", "keep"])
        writer.writerows(rows)

    template = Template((HERE / "fit.plumb.in").read_text())
    axes = json.loads((folder / "cal_rows.json").read_text())
    for name, keep in selected.items():
        if name == "calibrator":
            continue
        row_id = name + "_rows"
        subset = dict(axes, id=row_id, items=[axes["items"][i] for i in keep])
        (folder / f"{row_id}.json").write_text(
            json.dumps(subset, separators=(",", ":")) + "\n"
        )
        for letter, values in [
            ("y", y[keep]),
            ("l", x[keep].T),
            ("c", cov[np.ix_(keep, keep)]),
        ]:
            image = values.astype(">f4")
            np.testing.assert_array_equal(image, values)
            fits.writeto(folder / f"{name}_{letter}.fits", image)
        (work / f"{name}.plumb").write_text(template.substitute(mask=name, n=len(keep)))


def interval(field, estimate):
    lo, hi = Fraction(field["lo"]), Fraction(field["hi"])
    if not lo <= Fraction(float(estimate)) <= hi:
        raise ValueError(f"{estimate} outside [{float(lo)}, {float(hi)}]")
    return lo, hi


def certificate(work, name, fit, data):
    key = "calibration_ladder" if name == "calibrator" else "anchor_fit"
    body = json.loads((work / "runs" / name / "receipt.json").read_bytes())["body"]
    emitted = body["emitted"][key]
    if emitted["dof"] != len(fit.indices) - 46 or emitted["axes"][0]["id"] != "M_B":
        raise ValueError(f"wrong calibration or number of rows in {name}")
    interval(emitted["chi2_min"], fit.chi2)
    estimate = interval(emitted["mean"][0], fit.mean)
    if name in {"calibrator", "common"}:
        precise = refine(*data[:3], fit, body["findings"][key]["measures"])
        if not estimate[0] <= precise[0] <= precise[1] <= estimate[1]:
            raise ValueError("inconsistent coefficient bounds")
        estimate = precise
    return estimate, interval(emitted["cov_stat"][0][0], fit.variance)


def verify_bounds(bounds):
    (mean, var) = bounds["calibrator"]
    for key, (subset, subvar) in bounds.items():
        if key == "calibrator":
            continue
        lo, hi = subvar[0] - var[1], subvar[1] - var[0]
        if not 0 < lo <= hi:
            raise ValueError(f"{key} lacks positive contrast variance")
        # Use the lower benchmark bound proved by the stellar response control.
        limit = Fraction("1.218") if key == "common" else Fraction("2.602")
        if Fraction("0.15389") ** 2 <= limit**2 * hi:
            raise ValueError(f"{key} fails the claimed separation")
        if key == "common":
            if not (
                Fraction("0.12728448")
                < mean[0] - subset[1]
                <= mean[1] - subset[0]
                < Fraction("0.12728489")
            ):
                raise ValueError("common contrast changed")
            if not Fraction("0.12626") ** 2 < lo <= hi < Fraction("0.12628") ** 2:
                raise ValueError("common standard error changed")


def run(binary, source, directory, work, replay):
    use_data(source)
    data = inputs(directory)
    table = io.StringIO()
    estimates = summarize(data, table)
    if table.getvalue() != (HERE / "contrasts.csv").read_text():
        raise ValueError("independent fit results differ")
    reviewed = HERE / "reviewed.lock"
    if not replay:
        prepare(source, directory, work, data)
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed environment lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    results = {}
    total = 0
    for name in ["field", *estimates]:
        target = name + ".plumb"
        if replay:
            execute(binary, work, "replay", "runs/" + name, "--target", target)
        else:
            execute(binary, work, "check", "--locked", target, "--out", "runs/" + name)
        total += len(receipt(work, name))
        if name in estimates:
            results[name] = certificate(work, name, estimates[name], data)
        print(name, "verified", flush=True)
    verify_bounds(results)
    case = "potential_0_4"
    count = verify_brightening(data[1], data[2], estimates[case], results[case][1][0])
    print(f"Strict brightening verified on {count} affected stars.")
    size, lower, upper = verify_power(results, data[4])
    print(
        f"Numerical endpoints: size {float(size):.10f}, power {float(lower):.10f} to {float(upper):.10f}"
    )
    print(f"{total} expectations, {len(results)} fits, {len(results) - 1} contrasts")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the Plumb binary with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
