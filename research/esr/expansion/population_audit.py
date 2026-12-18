"""Check the DESI clock inequality under each sampling model, without conditioning the search."""

from copy import copy
from fractions import Fraction
from pathlib import Path
import tempfile
import csv
import json

import numpy as np

from audits import call, value
from observations import options, unique, write, HERE
from pooled import weights, histories
from render import expansion, literal
from resolution import extra
from search import Study
from stacks import prediction
from validation import PROBES

SOURCE = HERE / "population"
HEADER = "case noise prediction measured sigma chi2 witness_shift status body_sha256"


def content(a):
    with (a.out / "wang_bins.csv").open() as f:
        rows = list(csv.DictReader(f))
    z, t, s = (np.array([float(r[k]) for r in rows]) for k in ("z4", "t4", "s4"))
    if (z[4], z[1], z[5]) != (0.06746031425, 0.09283060575, 0.1001522949):
        raise ValueError("order identity uses another sample")
    coef = np.array([0, 1.0, 0, -1.0, -0.222, -0.778, 0, 1.0])
    measured = coef @ t
    text = """import identity
import std.cosmology.lcdm
import std.math.quadrature (gauss_legendre_8)
import std.cosmology.flrw (cosmo.posterior_lineage)

role galaxy.split: Gyr
inference wang_archive: cosmo.posterior_lineage {
}
assumption calibration.onset: calibration
    "Wang, Lei & Fan arXiv 2601.07345v2 Figs 4 and 5. Median delayed-exponential onset ages measure proper time at the group mean z minus a formation term. No differential age calibration error."
assumption regime.stable: regime
    "One constant formation term per mass group. No drift from selection."
assumption regime.ordered: regime
    "Positive nondecreasing H. In log(1+z) a trailing segment then takes no greater share of the interval than its share of the log span."
assumption regime.drift: regime
    "Sensitivity only. Replace constant formation by an unknown shift in the population contrast of up to one Gyr in either direction."
assumption regime.time: regime
    "Cosmological redshift, comoving proper time, known redshifts and the expanding branch. Integral on 0 <= z <= 0.2."
assumption numeric.clock: numerical
    "Gauss-Legendre 8 at these frozen histories checked against an independent integration to 1e-6 Gyr."
assumption stat.published: statistical
    "Independent Gaussian diagnostic using the eight reported MAD over square root n scales."
assumption stat.reselect: statistical
    "Gaussian diagnostic with covariance from 4096 galaxy resamples repeating the mass and redshift cuts. Endpoints fixed at the observed means in the comparison."

"""
    text += (
        "def observed = diagnostic("
        + ", ".join(literal(t[j]) for j in (1, 3, 4, 5, 7))
        + ")\n"
    )
    modules = {"observations.plumb": text}
    noise = {}
    for key, cov in weights(a.out, s):
        if key == "within":
            continue
        noise[key] = np.sqrt(coef @ cov @ coef)
        terms = [
            f"({literal(coef[i])}) * ({literal(coef[j])}) * ({literal(cov[i, j])})"
            for i in range(8)
            for j in range(8)
            if coef[i] * cov[i, j] * coef[j] != 0
        ]
        expr = "\n    + ".join(terms)
        modules[key + ".plumb"] = f"""import observations

def variance_{key} = {expr}
inference split_{key}: galaxy.split {{
  value observed * 1 Gyr
  noise gaussian(sigma = sqrt(variance_{key}) * 1 Gyr) assuming stat.{key}
  derived from wang_archive
  conditioned on common_time requires calibration.onset
}}
scope order_{key} {{
  allow calibration.onset, regime.stable, regime.ordered, regime.drift, regime.time, numeric.clock
  check contrast: split_{key} accept chi2 <= 9
}}
"""
    text = """import observations
import models

theory ordered {
  param slack in [0,40] Gyr
  predict galaxy.split = -slack assuming regime.stable, regime.ordered, calibration.onset, regime.time
}
theory unlinked {
  def illustrative_scale = 1
}
theory time_curve {
  def h = 70
  def r(z) = 1
  def radial(z) = z
  def age(z) = -z/2 * sum(row in gauss_legendre_8,
      let t = z*(row["node"]+1)/2 in row["weight"] * r(t)/(1+t))
}
"""
    tests = {"ordered": 0.0, "free_formation": measured, "unlinked": None}
    with tempfile.TemporaryDirectory() as tmp:
        context = copy(a)
        context.out = Path(tmp)
        sample = Study(context)
    sample.args = a
    sel = (*PROBES, "p1_34")
    for r in histories(sample, "des"):
        if r.model.label not in sel:
            continue
        name = "clock_" + r.model.label
        tests[name] = coef @ prediction(r, z)
        nodes = ", ".join(f"age({literal(z[j])})" for j in (1, 3, 4, 5, 7))
        variants = [(name, "", "", "stable")]
        if r.model.label == "lcdm":
            variants.append(
                ("free_formation", "  param shift in [-1,1] Gyr\n", " + shift", "drift")
            )
        for model, param, extra_term, premise in variants:
            text += f"""
theory {model} extends time_curve {{
  override def h = {literal(r.theta[0])}
{param}{expansion(r.model, r.theta)}  predict galaxy.split = diagnostic({nodes}) / (h * (1 km/s/Mpc)){extra_term}
    assuming regime.{premise}, regime.time, calibration.onset, numeric.clock
}}
"""
    if len(tests) != 3 + len(sel):
        raise ValueError("incomplete comparison")
    modules["theories.plumb"] = text
    cases = {}
    for key, sig in noise.items():
        text = f"import theories\nimport {key}\n\n"
        for name, pred in tests.items():
            case = f"{name}_{key}"
            text += f"audit {case}: {name} against order_{key}\n"
            cases[case] = key, pred, measured, sig
        modules[f"test_{key}.plumb"] = text
    modules["joint.plumb"] = """import published
import reselect

scope order_overlap {
  allow calibration.onset, regime.stable, regime.ordered, regime.drift, regime.time, numeric.clock
  check contrast: split_published, split_reselect accept chi2 <= 9
}
"""
    modules["overlap.plumb"] = """import theories
import joint

audit overlap: ordered against order_overlap
"""
    cases["overlap"] = "overlap", None, measured, ""
    return modules, cases


def main():
    a = options(extra)
    binary = a.binary.resolve()
    root = a.scratch.resolve()
    root.mkdir(parents=True, exist_ok=True)
    modules, cases = content(a)
    modules.update(
        {
            "identity.plumb": (SOURCE / "identity.plumb").read_text(),
            "models.plumb": (HERE / "native" / "models.plumb").read_text(),
        }
    )
    if not a.replay:
        if any(root.iterdir()):
            raise ValueError("empty destination required")
        for k, v in modules.items():
            (root / k).write_text(v)
        call(root, binary, "lock", ".")
    if any((root / k).read_text() != v for k, v in modules.items()):
        raise ValueError("different sources")
    call(root, binary, "lock", "--check", ".")
    records = []
    for tag in ("identity", *cases):
        cmd = (
            ["check", "identity.plumb"]
            if tag == "identity"
            else [
                "audit",
                "overlap.plumb" if tag == "overlap" else f"test_{cases[tag][0]}.plumb",
                "--case",
                tag,
            ]
        )
        file = root / "receipts" / tag / "receipt.json"
        if not a.replay:
            call(root, binary, *cmd, "--offline", "--locked", "--out", file.parent)
        call(root, binary, "replay", file, "--target", cmd[1], "--offline")
        receipt = json.loads(file.read_bytes(), object_pairs_hook=unique)
        body = receipt["body"]
        digest = receipt["envelope"]["body_sha256"]
        if tag == "identity":
            if len(body["findings"]) != 8 or any(
                r["disposition"]["outcome"]["outcome"] != "conditional_result"
                for r in body["findings"].values()
            ):
                raise ValueError("proof")
            records.append([tag, "", "", "", "", "", "", "identities", digest])
            continue
        key, pred, t, sig = cases[tag]
        state = body["audit_summary"]["status"]
        score = ""
        expected = "incomplete"
        finding = body["findings"][f"order_{key}::contrast"]
        if (
            tag == "overlap"
            and finding["disposition"].get("reason") != "unknown_dataset_dependence"
        ):
            raise ValueError("joint alternatives should be refused")
        shift = ""
        if tag.startswith("free_formation_"):
            shift = float(Fraction(finding["measures"]["witness.shift"]))
            if not -1 <= shift <= 1:
                raise ValueError("formation domain")
            pred = cases["clock_lcdm_" + key][1] + shift
        if pred is not None:
            target = ((pred - t) / sig) ** 2
            expected = "contradicted" if target > 9 else "consistent"
            score = value(finding["measures"])
            if abs(score - target) > 1e-5:
                raise ValueError((tag, score, target))
        if state != expected:
            raise ValueError((tag, state, expected))
        records.append(
            [
                tag,
                key,
                pred if pred is not None else "",
                t,
                sig,
                score,
                shift,
                state,
                digest,
            ]
        )
    dest = a.out / "wang_audits.csv"
    if a.replay:
        with tempfile.TemporaryDirectory() as tmp:
            check = Path(tmp) / dest.name
            write(check, HEADER, records)
            if check.read_bytes() != dest.read_bytes():
                raise ValueError("changed decisions")
    else:
        write(dest, HEADER, records)
    print("population", len(records) - 1, "audits and 8 identities")


if __name__ == "__main__":
    main()
