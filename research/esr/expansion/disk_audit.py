"""Replay each exact-clock and five-disk witness against the same standard modules."""

from concurrent.futures import ThreadPoolExecutor
from itertools import batched
import json
import numpy as np

from age_native import duration_claim
from age_shape import read
from audits import call, extra, value, MODULES
from disk_refit import CUT
from external import disks, masers
from observations import options, unique, write
from render import SOURCE, literal, render
from search import Study
from transfer import fitted

KEEP = {"lcdm", "cpl", "p2_17", "p1_148", "b4_05_12345", "b5_12_123456789abc"}
HEADER = """import bridge
import std.astronomy.ladder.megamaser_2020

-- Keep each distance inside the released interval. Apply the flow
-- budget separately. Do not multiply or sum these with the training loss.
assumption regime.maser: regime
    "Use the angular-diameter distance of this flat expansion. The central mass and host share a cosmological redshift."
def in_myr(rate) = 1000 * (1 / (rate * (1 km/s/Mpc))) / 1 Gyr
"""


def case(row, fit, hosts):
    key = row["panel"]
    stage = row["stage"]
    tag = key + "_" + row["model"] + "_" + stage
    name = "trial_" + tag
    text = render(tag, fit, "des_geometry", key == "des_step").split("\naudit ")[0]
    text += f"""
theory {name} extends history_{tag} {{
  assume regime.maser, regime.geometry, numeric.integration,
      calibration.mcp2020_disks, stat.mcp2020_fiducial_flow
  def da(z): Mpc = c / (h * (1 km/s/Mpc)) * radial(z) / (1+z)
"""
    for host, _, _, _, _, _, z, *_ in masers(fit, hosts):
        text += f"""  def z_{host} = {literal(z)}
  predict maser.{host}_distance = da(z_{host})
  predict maser.{host}_recession = c * z_{host}
"""
    text += "}\n"
    for host, _ in hosts:
        text += f"""compare {host}_{tag}: mcp2020_{host}_distance ~ {name}
  expect compared
  by exclusion_contour
"""
    velocity = ", ".join(f"mcp2020_{host}_velocity" for host, _ in hosts)
    checks = {"flow": float(row["flow"])}
    text += f"""compare flow_{tag}: {velocity} ~ {name}
  accept chi2 <= {CUT}
  expect {"compared" if checks["flow"] <= CUT else "conflict"}
  by gaussian_ldlt
"""
    if stage in ("refit", "contrast"):
        text += duration_claim(fit.model, fit.theta, tag)
    if stage in ("refit", "anchor", "contrast"):
        for field, obs, assume, limit in (
            (
                "clocks",
                "moresco_2020_cc15",
                "calibration.cc_bc03, regime.stellar_clock",
                25,
            ),
            ("compressed_sn", "des_dovekie_split_sn", "calibration.dovekie_split", 27),
            (
                "geometry",
                "desi_dr2_bao",
                "regime.template_near_fiducial, ontology.cold_dark_matter",
                25,
            ),
        ):
            text += f"""compare {field}_{tag}: {obs} ~ {name}
  assuming {assume}
  accept chi2 <= {limit}
  expect {"compared" if float(row[field]) <= limit else "conflict"}
  by gaussian_ldlt
"""
            checks[field] = float(row[field])
    return text, tag, row, checks


def jobs(study, hosts):
    saved, others = [], []
    rows = read(study.args.out, "age_disk_points")
    for key in ("des", "des_step"):
        p, fits = fitted(study, key)
        for row in rows:
            if row["panel"] != key:
                continue
            keep = row["model"] in KEEP or row["stage"] == "anchor"
            if study.args.selected and not keep:
                continue
            base = fits[row["model"]]
            t = np.array(
                [
                    float(row["h"]),
                    *[float(row[f"p{k}"]) for k in range(1, len(base.theta))],
                ]
            )
            lo, hi, _ = base.model.box()
            if not np.all((lo <= t) & (t <= hi)):
                raise ValueError("point outside box")
            f = p.result(base.model, t)
            if abs(f.chi - base.chi - float(row["training_cost"])) > 1e-6:
                raise ValueError("wrong training cost")
            if (
                row["stage"] not in ("original", "anchor")
                and abs(f.model.elapsed(t) - 0.68) > 1e-11
            ):
                raise ValueError("wrong measured duration")
            (saved if keep else others).append(case(row, f, hosts))
    yield "selected", saved
    for i, batch in enumerate(batched(others, 24)):
        yield f"batch_{i:03d}", batch


def group(a, hosts, job):
    label, cases = job
    folder = a.scratch.resolve() / label
    files = {k: (SOURCE / k).read_text() for k in MODULES}
    files["witnesses.plumb"] = HEADER + "\n".join(v[0] for v in cases)
    source = "witnesses.plumb"
    if not a.replay and not (folder / "plumb.lock").exists():
        folder.mkdir(parents=True, exist_ok=True)
        if any(folder.iterdir()):
            raise ValueError("fresh destination required")
        for k, v in files.items():
            (folder / k).write_text(v)
        call(folder, a.binary, "lock", ".")
    elif any((folder / k).read_text() != v for k, v in files.items()):
        raise ValueError((label, "changed locked inputs"))
    receipt = folder / "proof/receipt.json"
    call(folder, a.binary, "lock", "--check", ".")
    if not a.replay and not receipt.exists():
        call(
            folder, a.binary, "check", source, "--locked", "--offline", "--out", "proof"
        )
    call(folder, a.binary, "replay", receipt, "--target", source, "--offline")
    doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
    entries = doc["body"]["findings"]
    rows = []
    for _, tag, r, checks in cases:
        if (
            r["stage"] in ("refit", "contrast")
            and entries.pop("match_" + tag)["disposition"]["outcome"]["outcome"]
            != "conditional_result"
        ):
            raise ValueError("wrong duration")
        for name, _ in hosts:
            if (
                entries.pop(name + "_" + tag)["disposition"]["outcome"]["outcome"]
                != "compared"
            ):
                raise ValueError("disk membership")
        gap = 0
        for k, v in checks.items():
            check = entries.pop(k + "_" + tag)
            result = check["disposition"]["outcome"]["outcome"]
            limit = {"flow": CUT, "compressed_sn": 27, "clocks": 25, "geometry": 25}[k]
            if result != ("conflict" if v > limit else "compared"):
                raise ValueError((tag, k, result))
            score = value(check["measures"])
            gap = max(gap, abs(score - v))
        if gap > 1e-5:
            raise ValueError((tag, "score discrepancy", gap))
        rows.append(
            [
                r["panel"],
                r["model"],
                r["stage"],
                checks["flow"],
                len(checks) + len(hosts),
                gap,
                label,
                doc["envelope"]["body_sha256"],
            ]
        )
    if entries:
        raise ValueError("unmatched comparison")
    return rows


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")
    p.add_argument("--selected", action="store_true")


def run(a):
    if not a.scratch or (a.selected and not a.replay):
        raise ValueError("provide scratch and reserve selected for replay")
    a.binary = a.binary.resolve()
    study = Study(a, write_overlap=False)
    hosts = list(disks(study.lib))[:5]
    data = []
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        for records in pool.map(lambda job: group(a, hosts, job), jobs(study, hosts)):
            data.extend(records)
    dst = a.out / "age_disk_audits.csv"
    if a.replay:
        expected = [
            list(row.values())
            for row in read(a.out, "age_disk_audits")
            if not a.selected or row["batch"] == "selected"
        ]
        if expected != [
            [f"{v:.10g}" if isinstance(v, float) else str(v) for v in r] for r in data
        ]:
            raise ValueError("disk replay changed")
    else:
        write(
            dst, "panel model stage flow comparisons max_error batch body_sha256", data
        )
    print("disk points", len(data))


if __name__ == "__main__":
    run(options(flags))
