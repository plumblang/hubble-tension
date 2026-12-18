"""Generate and replay ordinary Plumb vector comparisons. No new scientific schema."""

import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from itertools import batched

import numpy as np

from chain_test import PREFIX
from geometry import panels, replacements, score
from joint import MAIN, PAIR_Z
from predictions import FOREST_CUT, PAIR_CUT
from radial_refit import TWO
from releases import (
    DH,
    DM,
    EXP,
    FOCUS,
    MODELS,
    Point,
    basis,
    join,
    options,
    pick,
    write,
)
from reserve import CUT, DROP, NONE
from supplement import recovered

# isort: split
from audits import call, extra
from dr16_audit import artifact
from observations import unique
from render import expansion, literal

PRELUDE = """import std.cosmology.lss.desi_dr2_bao
import std.cosmology.flrw
import std.math.quadrature (gauss_legendre_8)
import models

role ap.d_m_over_d_h(z: cosmo.redshift) "Transverse divided by radial comoving distance, D_M / D_H."

assumption regime.radial: regime
    "Standard cosmological redshift, positive H on [0, 2.5], D_H = c/H. Replace each estimator by its value at the effective redshift."
assumption regime.transverse: regime
    "Flat FLRW, D_M = (c/H0) integral of H0/H from zero to z."
assumption calibration.single: calibration
    "One positive uncalibrated amplitude c/(H0 r_d) per fit. No standard value of the ruler."
assumption numeric.distance: numerical
    "Polynomial primitive or composite Gauss-Legendre integral. Independently cross-checked against a second quadrature."
assumption regime.unified: regime
    "LRG2 DR2 and the unified tracer EQ2 reconstruction and template transfer. Sanders et al. 2608.27830v2 Table IX."
assumption regime.lya_model: regime
    "Forest anisotropy, continuum, velocities and broadband template port to this history. No new prediction for growth."
assumption regime.mask: regime
    "DES Y6 angular BAO template and photometric-redshift selection transfer. 2601.14864v2 Eq. 27, DR1tiles cut."
assumption stat.between: statistical
    "Each distinct-redshift marginal is Gaussian with its tabulated covariance. Set unavailable cross-bin terms to zero. Do not pool reductions."
inference y6_angular_galaxies: cosmo.posterior_lineage {
}
"""
LAW = """
theory history {
  param amplitude
  def h = 70
  def r(z) = 1
  def radial(z) = z
  predict bao.d_h_over_r_d(z) = amplitude * r(z)
    assuming regime.radial, calibration.single, regime.template_near_fiducial, ontology.cold_dark_matter
  predict bao.d_m_over_r_d(z) = amplitude * radial(z)
    assuming regime.radial, regime.transverse, calibration.single, numeric.distance,
             regime.template_near_fiducial, ontology.cold_dark_matter
  predict ap.d_m_over_d_h(z) = radial(z) / r(z)
    assuming regime.radial, regime.transverse, numeric.distance,
             regime.template_near_fiducial, ontology.cold_dark_matter
}
"""
NEGATIVE = """
compare no_template_transfer: radial_pair ~ history
  at amplitude = 15
  assuming regime.template_near_fiducial, ontology.cold_dark_matter
  accept chi2 <= 9
  expect blocked incompatible_conditioning
  by gaussian_ldlt
compare reused_forest: broadband, full_forest ~ history
  at amplitude = 15
  assuming regime.template_near_fiducial, ontology.cold_dark_matter, regime.lya_model
  accept chi2 <= 9
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
"""
SELECT = (*FOCUS, "fluid", "p2_1", "b4_12_123456789abc", "b0_12_123456789abc")


def inputs(args):
    d = basis(args)[0]
    m = panels(args, d)
    _, f, a = replacements(args, d)
    b = m["narrow"]
    if args.supplement:
        b = join(d.subset(d.z < 0.8), recovered(args.out))
    lrg = "desi_dr1_dr2_tracers"
    forest = "benchmark.sdss_desi_lya_forest_volume"
    radial = pick(b, *[(z, DH) for z in PAIR_Z])
    pair = pick(b, *[(z, r) for z in PAIR_Z for r in (DM, DH)])
    data = {
        "radial_pair": (radial, lrg, "regime.unified", 9.0),
        "distance_pair": (pair, lrg, "regime.unified", PAIR_CUT),
        "broadband": (f["smooth"], forest, "regime.lya_model", 9.0),
        "full_forest": (f["full"], forest, "regime.lya_model", FOREST_CUT),
        "split_forest": (f["split"], forest, "regime.lya_model", PAIR_CUT),
        "des_cut": (a["des_mask"], "y6_angular_galaxies", "regime.mask", 9.0),
    }
    if args.reserved:
        data["seven"] = (
            join(pair, f["full"], a["des_mask"]),
            lrg + ", " + forest + ", y6_angular_galaxies",
            "regime.unified, regime.lya_model, regime.mask",
            CUT,
        )
    return data


def source(data):
    files = {"models.plumb": (EXP / "native/models.plumb").read_text()}
    text = PRELUDE
    for key, (b, parents, requires, _) in data.items():
        n = len(b.y)
        names = [key + "_" + str(j) for j in range(n)]
        axes = artifact(
            "axis_manifest",
            key + "_axes",
            items=[
                {"id": name, "role": role, "unit": "1", "coordinate": "z=" + literal(z)}
                for name, role, z in zip(names, b.role, b.z, strict=True)
            ],
        )
        files[key + ".axes.json"] = axes
        pin = hashlib.sha256(axes.encode()).hexdigest()
        files[key + ".table.json"] = artifact(
            "table",
            key + "_values",
            axis_manifest_sha256=pin,
            columns=["value"],
            rows=[
                {"label": name, "values": {"value": literal(v)}}
                for name, v in zip(names, b.y, strict=True)
            ],
        )
        files[key + ".cov.json"] = artifact(
            "matrix",
            key + "_cov",
            axis_manifest_sha256=pin,
            labels=names,
            includes=[],
            entries=[[literal(c) for c in row] for row in b.cov],
        )
        text += f"""
artifact {key}_axes: Axes
  from "{key}.axes.json"
  rows {n}
artifact {key}_values: Table
  from "{key}.table.json"
  axes {key}_axes
  rows {n}
artifact {key}_cov: Matrix
  from "{key}.cov.json"
  axes {key}_axes
inference {key}: Vector[{key}_axes, Dimensionless] {{
  derived from {parents}
  value {key}_values["value"]
  noise gaussian(cov = {key}_cov) assuming stat.between
  conditioned on survey_{key} requires regime.template_near_fiducial, ontology.cold_dark_matter, {requires}
}}
"""
    files["observables.plumb"] = text + LAW
    return files


def table(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    data = {r["model"]: r for r in rows}
    if len(data) != len(rows) or set(data) != set(MODELS):
        raise ValueError(path)
    return data


def points(out, sample, fit):
    rows = table(out / "fits" / (fit + "_" + sample + ".csv"))
    return {
        k: Point(
            MODELS[k],
            np.array(
                [v["h"]] + [v["p" + str(j)] for j in range(1, int(v["k"]))], float
            ),
            None if fit == NONE and not v["amp"] else float(v["amp"]),
            float(v["chi2"]),
            float(v["step"]),
        )
        for k, v in rows.items()
    }


RULES = {
    "absent_pair": [("radial_pair", True), ("distance_pair", False)],
    "absent_forest": [
        ("broadband", False),
        ("full_forest", False),
        ("split_forest", False),
    ],
    "narrow": [("des_cut", False)],
    "narrow_full": [("full_forest", False)],
}


RESERVED = {
    DROP: [(key, False) for key in ("distance_pair", "full_forest", "des_cut", "seven")]
}
EXAMPLES = (
    "lcdm",
    "constant",
    "p1_48",
    "p1_248",
    "p1_348",
    "p1_123456789",
    "p1_148",
    "b4_05_12345",
    "b2_10_79",
    "b2_12_8b",
    "b5_10_123456789a",
)


def cases(args):
    if args.radial:
        return {name: [("radial_pair", True)] for name in (NONE, TWO)}
    if args.supplement:
        return {PREFIX + DROP: RESERVED[DROP]}
    return RESERVED if args.reserved else RULES


def jobs(args):
    rules = cases(args)
    selected = EXAMPLES if args.reserved or args.radial else SELECT
    if args.supplement:
        selected = (*selected, "b2_08_8")
    for sample in MAIN:
        tag = "reserve_" + sample if args.reserved else sample
        if args.radial:
            tag = "radial_" + sample
        if args.supplement:
            tag = PREFIX + tag
        all_fits = {fit: points(args.out, sample, fit) for fit in rules}
        yield sample, "selected_" + tag, selected, all_fits
        if not args.selected:
            for j, ks in enumerate(
                batched([k for k in MODELS if k not in selected], 32)
            ):
                yield sample, "batch_" + tag + f"_{j:03d}", ks, all_fits


def case(k, histories, data, rules):
    content = ""
    expected = {}
    for train, checks in rules.items():
        pt = histories[train][k]
        name = train + "_" + k
        content += (
            f"""
theory fit_{name} extends history {{
  override def h = {literal(pt.theta[0])}
"""
            + expansion(pt.model, pt.theta)
            + "}\n"
        )
        for label, free in checks:
            block, _, conds, budget = data[label]
            if not free and pt.amp is None:
                raise ValueError("missing ruler normalization")
            amp, chi = score(block, *pt.values(block.z), None if free else pt.amp)
            key = label + "_" + name
            disposition = "conflict" if chi > budget else "compared"
            expected[key] = (k, train, label, chi, disposition)
            content += f"""compare {key}: {label} ~ fit_{name}
  at amplitude = {literal(amp)}
  assuming regime.template_near_fiducial, ontology.cold_dark_matter, {conds}
  accept chi2 <= {literal(budget)}
  expect {disposition}
  by gaussian_ldlt
"""
    return content, expected


def project(args, tag, files, filename):
    path = args.scratch.resolve() / tag
    binary = args.binary.resolve()
    receipt = path / "proof/receipt.json"
    if not args.replay and not (path / "plumb.lock").exists():
        path.mkdir(parents=True, exist_ok=True)
        if any(path.iterdir()):
            raise ValueError(("nonempty target", path))
        for key, source in files.items():
            (path / key).write_text(source)
        call(path, binary, "lock", ".")
    else:
        for key, source in files.items():
            if (path / key).read_text() != source:
                raise ValueError(("changed source", path, key))
    call(path, binary, "lock", "--check", ".")
    if not args.replay and not receipt.exists():
        call(path, binary, "check", filename, "--locked", "--offline", "--out", "proof")
    call(path, binary, "replay", receipt, "--target", filename, "--offline")
    doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
    return doc["body"]["findings"], doc["envelope"]["body_sha256"]


def decimal(v):
    # Exact rational Gaussian scores for the GL rules can have 65000-digit
    # numerators. Keep rational arithmetic in Plumb. Only read a display value.
    a, _, b = v.partition("/")
    return float(Decimal(a) / Decimal(b or "1"))


def run_job(args, files, data, item, rules=None):
    sample, tag, ks, fits = item
    selected = tag.startswith("selected_")
    text = "import observables\n" + (NEGATIVE if selected else "")
    checks = {}
    for k in ks:
        s, x = case(k, fits, data, cases(args) if rules is None else rules)
        text += s
        checks.update(x)
    findings, digest = project(args, tag, {**files, "cases.plumb": text}, "cases.plumb")
    out = []
    if selected:
        for key, reason in (
            ("no_template_transfer", "incompatible_conditioning"),
            ("reused_forest", "unknown_dataset_dependence"),
        ):
            if findings.pop(key)["disposition"].get("reason") != reason:
                raise ValueError(key)
            out.append([sample, "control", "blocked", key, reason, "", "", tag, digest])
    for key, (k, train, test, chi, expected) in checks.items():
        f = findings.pop(key)
        result = f["disposition"]["outcome"]["outcome"]
        m = f["measures"]
        v = m["chi2"]
        hi = decimal(v["hi"] if isinstance(v, dict) else v)
        lo = decimal(v["lo"]) if isinstance(v, dict) else hi
        if result != expected or max(abs(hi - chi), abs(lo - chi)) > 1e-5:
            raise ValueError((key, lo, hi, chi, expected, result))
        out.append([sample, k, train, test, result, lo, hi, tag, digest])
    if findings:
        raise ValueError("unknown comparison")
    return out


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")
    p.add_argument("--selected", action="store_true")
    mode = p.add_mutually_exclusive_group()
    for flag in ["--reserved", "--supplement", "--radial"]:
        mode.add_argument(flag, action="store_true")


def run(args):
    if args.supplement:
        args.reserved = True
    data = inputs(args)
    files = source(data)
    if args.supplement:
        files["observables.plumb"] = files["observables.plumb"].replace(
            "2608.27830v2 Table IX.",
            "2608.27830v2 Fig 7 supplement, Zenodo 22135162. Assume the Gaussian reconstructed from their per-tracer chi-squares, including EQ2, in place of Table IX.",
        )
    records = []
    with ThreadPoolExecutor(max_workers=args.jobs) as workers:
        for rows in workers.map(
            lambda item: run_job(args, files, data, item), jobs(args)
        ):
            records.extend(rows)
            if len(records) % 4480 < 240:
                print(len(records), rows[0][-2], flush=True)
    out = args.out / ("selected.csv" if args.selected else "comparisons.csv")
    if args.reserved:
        out = args.out / (
            "reserved_selected.csv" if args.selected else "reserved_checks.csv"
        )
    if args.supplement:
        out = args.out / (PREFIX + out.name)
    if args.radial:
        out = args.out / (
            "radial_selected.csv" if args.selected else "radial_checks.csv"
        )
    export(args, out, records)


def export(args, out, records):
    if args.replay:
        with out.open() as f:
            old = list(csv.reader(f))[1:]
        if len(old) != len(records):
            raise ValueError("case count")
        for row, new in zip(old, records, strict=True):
            if row != [f"{v:.10g}" if isinstance(v, float) else str(v) for v in new]:
                raise ValueError(("replay", row, new))
    else:
        write(
            out, "sample model training test result lower upper batch sha256", records
        )
    print(len(records), "checks")


if __name__ == "__main__":
    run(options(flags))
