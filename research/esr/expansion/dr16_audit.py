"""Compile the two alternative radial eBOSS tests and the no-pooling control."""

from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from itertools import batched
import json

import numpy as np
from eboss import costs

from audits import call, extra, value
from dr16 import Z, extractions
from observations import HERE, options, unique, write
from render import literal, expansion
from search import Study
from transfer import fitted


COMMON = """import std.cosmology.lss.eboss_dr16_qso
import std.cosmology.lss.growth
import std.cosmology.flrw
import std.math.quadrature (gauss_legendre_8)
import models

assumption regime.late_radial: regime
    "Expansion in FLRW, at the two effective redshifts, with a single unknown positive c/(H0 r_d) and 0 <= z <= 2.5."
assumption regime.bao_only: regime
    "DR16 BAO-only LRG and QSO extraction transfers, including the reconstruction template and window averaging."
assumption stat.radial_blocks: statistical
    "Use each radial marginal with reported total variance, setting the cross-sample covariance to zero as in Alam et al. Eq. 23 and discussion."

artifact pair_axes: Axes
  from "axes.json"
  rows 2
"""
SOURCES = {
    "bao": "regime.bao_only",
    "plus": "regime.eboss_gr_reconstruction, regime.eboss_dr16_qso_template",
}

MEASUREMENT = """
artifact {key}_values: Table
  from "{key}.table.json"
  axes pair_axes
  rows 2
artifact {key}_cov: Matrix
  from "{key}.cov.json"
  axes pair_axes

inference dr16_{key}: Vector[pair_axes, Dimensionless] {{
  derived from eboss_lrg_dr16_catalogue, benchmark.eboss_dr16_qso_clustering
  value {key}_values["value"]
  noise gaussian(cov = {key}_cov) assuming stat.radial_blocks
  conditioned on radial_{key} requires regime.template_near_fiducial,
      ontology.cold_dark_matter, {conditions}
}}
"""
BASE = """
theory distance_law {
  param amplitude
  def h = 70
  def r(z) = 1
  def radial(z) = z
  predict bao.d_h_over_r_d(z) = amplitude * r(z)
      assuming regime.late_radial, regime.template_near_fiducial, ontology.cold_dark_matter
}
"""
CONTROL = """
compare missing_reconstruction: dr16_plus ~ distance_law
  at amplitude = 15
  accept chi2 <= 9
  expect blocked incompatible_conditioning
  by gaussian_ldlt
compare overlapping_reductions: dr16_bao, dr16_plus ~ distance_law
  at amplitude = 15
  assuming regime.bao_only, regime.eboss_gr_reconstruction, regime.eboss_dr16_qso_template
  accept chi2 <= 9
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
"""


def artifact(kind, name, **fields):
    return (
        json.dumps(
            dict(schema_version="plumb." + kind + "/v1", id=name, **fields),
            indent=2,
            allow_nan=False,
        )
        + "\n"
    )


def common(study):
    labels = ["lrg", "qso"]
    axes = artifact(
        "axis_manifest",
        "pair_axes",
        items=[
            dict(id=lab, role="bao.d_h_over_r_d", unit="1", coordinate="z=" + str(z))
            for lab, z in zip(labels, Z, strict=True)
        ],
    )
    files = {
        "axes.json": axes,
        "models.plumb": (HERE / "native/models.plumb").read_text(),
    }
    pin = hashlib.sha256(axes.encode()).hexdigest()
    text = COMMON
    for block in extractions(study.lib, study.args.cache):
        key = block.name
        text += MEASUREMENT.format(key=key, conditions=SOURCES[key])
        files[key + ".table.json"] = artifact(
            "table",
            key + "_values",
            axis_manifest_sha256=pin,
            columns=["value"],
            rows=[
                dict(label=lab, values=dict(value=literal(y)))
                for lab, y in zip(labels, block.y[1::2], strict=True)
            ],
        )
        files[key + ".cov.json"] = artifact(
            "matrix",
            key + "_cov",
            axis_manifest_sha256=pin,
            labels=labels,
            includes=[],
            entries=[[literal(c) for c in row] for row in block.cov[1::2, 1::2]],
        )
    files["radial.plumb"] = text + BASE
    return files


def case(tag, r, entries):
    text = (
        f"""theory expansion_{tag} extends distance_law {{
  override def h = {literal(r.theta[0])}
"""
        + expansion(r.model, r.theta)
        + "}\n"
    )
    checks = {}
    for name, conditions in SOURCES.items():
        row = entries[name]
        key = tag + "_" + name
        chi = float(row["radial_chi2"])
        checks[key] = (row, chi)
        expect = "conflict" if chi > 9 else "compared"
        text += f"""compare {key}: dr16_{name} ~ expansion_{tag}
  at amplitude = {literal(row["radial_scale"])}
  assuming regime.template_near_fiducial, ontology.cold_dark_matter, {conditions}
  accept chi2 <= 9
  expect {expect}
  by gaussian_ldlt
"""
    return text, checks


ARCHIVE = {
    "lcdm",
    "constant",
    "stretch",
    "cpl",
    "p1_148",
    "p2_17",
    "p2_127",
    "p2_167",
    "p2_179",
    "b4_05_12345",
    "b5_12_123456789abc",
}
KEYS = ("training", "extraction", "model")


def jobs(study):
    with (study.args.out / "eboss.csv").open() as f:
        rows = list(csv.DictReader(f))
    data = {tuple(r[k] for k in KEYS): r for r in rows}
    if len(data) != len(rows):
        raise ValueError("duplicate eBOSS row")
    keep, others = [], []
    for trial in ("des_late", "des_late_step"):
        _, fits = fitted(study, trial)
        for name, r in fits.items():
            tag = trial + "_" + name
            entries = {k: data.pop((trial, k, name)) for k in SOURCES}
            if any(
                abs(r.chi - float(e["training_chi2"])) > 1e-5 for e in entries.values()
            ):
                raise ValueError(("stale fit", tag))
            if name in ARCHIVE:
                keep.append(case(tag, r, entries))
            elif not study.args.selected:
                others.append(case(tag, r, entries))
    if data or len(keep) != 2 * len(ARCHIVE):
        raise ValueError("coverage")
    yield "selected", keep
    for j, group in enumerate(batched(others, 32)):
        yield f"batch_{j:03d}", group


def recovered(study):
    with (study.args.out / "eboss_recovery.csv").open() as f:
        rows = list(csv.DictReader(f))
    data = {(r["training"], r["model"]): r for r in rows}
    if len(rows) != len(data):
        raise ValueError("duplicate refits")
    keep, others = [], []
    blocks = list(extractions(study.lib, study.args.cache))
    for trial in ("des_late", "des_late_step"):
        p, fits = fitted(study, trial)
        for name, r in fits.items():
            row = data.pop((trial, name))
            if row["status"] in ("fixed_shape", "outside_box", "inside"):
                continue
            if study.args.selected and name not in ARCHIVE:
                continue
            t = np.array(
                [
                    float(row["h"]),
                    *[float(row[f"p{i}"]) for i in range(1, len(r.theta))],
                ]
            )
            lo, hi, _ = r.model.box()
            if not np.all((lo <= t) & (t <= hi)):
                raise ValueError("witness outside parameter box")
            q = p.result(r.model, t)
            if abs((q.chi - r.chi) - float(row["training_cost"])) > 1e-5:
                raise ValueError("stale training loss")
            entries = {}
            for block in blocks:
                values = costs(block, q)
                if (
                    values[6] > 9
                    or abs(values[6] - float(row[block.name + "_chi2"])) > 1e-6
                ):
                    raise ValueError("invalid recovery witness")
                entries[block.name] = dict(
                    training=trial,
                    extraction=block.name,
                    model=name,
                    radial_chi2=values[6],
                    radial_scale=values[5],
                )
            entry = case("repair_" + trial + "_" + name, q, entries)
            (keep if name in ARCHIVE else others).append(entry)
    if data or not keep:
        raise ValueError("recovery coverage")
    yield "selected", keep
    for j, group in enumerate(batched(others, 32)):
        yield f"batch_{j:03d}", group


def audit(args, files, work):
    from fractions import Fraction

    tag, items = work
    path = args.scratch.resolve() / tag
    text = (
        "import radial\n"
        + (CONTROL if tag == "selected" else "")
        + "\n".join(it[0] for it in items)
    )
    files = {**files, "cases.plumb": text}
    fresh = not args.replay and not (path / "plumb.lock").exists()
    if fresh:
        path.mkdir(parents=True, exist_ok=True)
        if any(path.iterdir()):
            raise ValueError("nonempty case folder")
        for key, source in files.items():
            (path / key).write_text(source)
        call(path, args.binary, "lock", ".")
    elif any((path / key).read_text() != source for key, source in files.items()):
        raise ValueError(("changed DR16 sources", path))
    call(path, args.binary, "lock", "--check", ".")
    receipt = path / "proof/receipt.json"
    if not args.replay and not receipt.exists():
        call(
            path,
            args.binary,
            "check",
            "cases.plumb",
            "--offline",
            "--locked",
            "--out",
            "proof",
        )
    call(path, args.binary, "replay", receipt, "--target", "cases.plumb", "--offline")
    doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
    findings = doc["body"]["findings"]
    if tag == "selected":
        for key, reason in (
            ("missing_reconstruction", "incompatible_conditioning"),
            ("overlapping_reductions", "unknown_dataset_dependence"),
        ):
            if findings.pop(key)["disposition"].get("reason") != reason:
                raise ValueError(key)
    out = []
    for _, cases in items:
        for key, (row, expected) in cases.items():
            f = findings.pop(key)
            outcome = f["disposition"]["outcome"]["outcome"]
            info = f["measures"]
            hi = value(info)
            v = info["chi2"]
            lo = float(Fraction(v["lo"])) if isinstance(v, dict) else hi
            if (
                outcome != ("conflict" if expected > 9 else "compared")
                or max(abs(hi - expected), abs(lo - expected)) > 1e-5
            ):
                raise ValueError(
                    ("different conditional scores", key, lo, hi, outcome, expected)
                )
            out.append(
                [
                    *(row[k] for k in KEYS),
                    outcome,
                    lo,
                    hi,
                    tag,
                    doc["envelope"]["body_sha256"],
                ]
            )
    if findings:
        raise ValueError("unexpected check")
    return out


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")
    p.add_argument("--selected", action="store_true")
    p.add_argument("--recovered", action="store_true")


def run(args):
    if not args.scratch or (args.selected and not args.replay):
        raise ValueError("provide scratch, use --selected only with --replay")
    args.binary = args.binary.resolve()
    study = Study(args, write_overlap=False)
    files = common(study)
    records = []
    items = recovered(study) if args.recovered else jobs(study)
    with ThreadPoolExecutor(max_workers=args.jobs) as workers:
        for group in workers.map(lambda job: audit(args, files, job), items):
            records.extend(group)
    file = args.out / ("dr16_recovered.csv" if args.recovered else "dr16_audits.csv")
    if args.replay:
        with file.open() as f:
            rows = [
                row
                for row in list(csv.reader(f))[1:]
                if not args.selected or row[-2] == "selected"
            ]
        if rows != [
            [f"{x:.10g}" if isinstance(x, float) else str(x) for x in r]
            for r in records
        ]:
            raise ValueError("DR16 replay changed")
    else:
        write(
            file,
            "training extraction model outcome lower upper batch body_sha256",
            records,
        )
    print("checked", len(records), "radial cases and two refusal controls")


if __name__ == "__main__":
    run(options(flags))
