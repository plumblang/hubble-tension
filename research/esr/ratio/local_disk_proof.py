"""Replay the exact same disk interval and velocity tests on every witness."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import batched
from types import SimpleNamespace

from checks import literal, project
from cluster_fit import table
from local_disks import hosts
from local_light import NAMES, subjects
from menu_verify import parse, render
from releases import MODELS, options, write

# isort: split
from audits import MODULES, value
from disk_audit import HEADER
from disk_refit import CUT
from external import masers
from render import SOURCE


def case(row, t, sample):
    law, s, k, tag = [row[x] for x in ("law", "sample", "model", "fit")]
    key = f"{law}_{s}_{k}_{tag}"
    model = MODELS[k]
    u = t.copy()
    u[0] = float(row["h"])
    if tag == "given" and u[0] != t[0]:
        raise ValueError("different rate")
    fit = SimpleNamespace(model=model, theta=u)
    text = f"""
theory mcp_{key} extends background {{
  assume regime.maser, regime.geometry, numeric.integration,
      calibration.mcp2020_disks, stat.mcp2020_fiducial_flow
  override def h = {literal(u[0])}
{render(model, u)}
  def da(z): Mpc = c / (h * (1 km/s/Mpc)) * radial(z) / (1+z)
"""
    for host, _, _, _, _, _, z, *_ in masers(fit, sample):
        text += f"""  def z_{host} = {literal(z)}
  predict maser.{host}_distance = da(z_{host})
  predict maser.{host}_recession = c * z_{host}
"""
    text += "}\n"
    for host, _ in sample:
        text += f"""compare {host}_{key}: mcp2020_{host}_distance ~ mcp_{key}
  expect compared
  by exclusion_contour
"""
    velocity = ", ".join(f"mcp2020_{host}_velocity" for host, _ in sample)
    expected = "compared" if row["outcome"] == "inside" else "conflict"
    text += f"""compare flow_{key}: {velocity} ~ mcp_{key}
  accept chi2 <= {CUT}
  expect {expected}
  by gaussian_ldlt
"""
    return key, text, expected


def verifier(a, sample, theta, prefix="mcp"):
    def check(job):
        j, group = job
        tag = f"{prefix}_{j:02d}"
        files = {k: (SOURCE / k).read_text() for k in MODULES}
        text = HEADER
        names = {}
        for r in group:
            identity = (r["law"], r["sample"], r["model"])
            key, code, expect = case(r, theta[identity], sample)
            names[key] = (identity, r, expect)
            text += code
        files["disks.plumb"] = text
        found, digest = project(a, tag, files, "disks.plumb")
        result = []
        for key, (fields, r, expect) in names.items():
            for h, _ in sample:
                if (
                    found[h + "_" + key]["disposition"]["outcome"]["outcome"]
                    != "compared"
                ):
                    raise ValueError(h)
            entry = found["flow_" + key]
            x = value(entry["measures"])
            if (
                abs(float(r["flow"]) - x) > 2.0e-7
                or entry["disposition"]["outcome"]["outcome"] != expect
            ):
                raise ValueError((key, x, r))
            result.append([*fields, r["fit"], expect, tag, digest])
        if len(found) != 6 * len(group):
            raise ValueError("missing comparisons")
        print(tag, len(found), flush=True)
        return result

    return check


def run(a):
    sample = hosts(a)
    theta = {(law, s, k): t for law, s, k, t, _ in subjects(a)}
    focus, others = [], []
    for r in table(a.out / "local_disks.csv"):
        (focus if r["model"] in NAMES else others).append(r)
    groups = [focus]
    if not a.selected:
        groups.extend(batched(others, 40))

    check = verifier(a, sample, theta)
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        rows = [r for part in pool.map(check, enumerate(groups)) for r in part]
    path = a.out / "local_disk_native.csv"
    if a.replay:
        with path.open() as f:
            old = list(csv.reader(f))[1:]
        if rows != [r for r in old if not a.selected or r[2] in NAMES]:
            raise ValueError("changed receipt")
    elif a.selected:
        raise ValueError("selection is for replay")
    else:
        write(path, "law sample model fit result project body_sha256", rows)


if __name__ == "__main__":
    run(options(parse))
