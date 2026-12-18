"""Validate common-duration witnesses with the pinned BC03 block and a separate quadrature."""

from fractions import Fraction
import json
from pathlib import Path
import re
import tempfile

import numpy as np

from age_shape import read
from audits import call
from histories import menu
from monotone import forms
from observations import options, write, unique
from render import SOURCE, expansion, literal
from resolution import extra

SOURCE_TEXT = """import std.cosmology.chronometers
import std.cosmology.flrw
import std.math.quadrature (gauss_legendre_8)

-- The common duration is a hypothetical target. No new measurement is introduced.
-- For each row retain all shape parameters, changing the absolute scale only.
-- Compute 1000 times the duration in Gyr using two GL8 panels, separately
-- from the external 32-node integral that set the scale.
assumption regime.relative_clocks: regime
    "Flat FLRW, positive expansion. Stellar ages trace proper time, 0 <= z <= 2.5."
def in_myr(rate) = 1000 * (1 / (rate * (1 km/s/Mpc))) / 1 Gyr
""" + (SOURCE / "models.plumb").read_text()


def duration_claim(model, t, tag):
    r = (
        expansion(model, t)
        .split("  override def radial", 1)[0]
        .split("  def integrand", 1)[0]
    )
    defs = f"def h = {literal(t[0])}\n" + r.replace("  override def ", "def ").replace(
        "  def ", "def "
    )
    defs = re.sub(
        r"\b(h|r|axis|length|density|area|kernel)\b",
        lambda a: a[0] + "_" + tag,
        defs,
    )
    return (
        defs
        + f"""def integrand_{tag}(z) = r_{tag}(z)/(1+z)
def duration_{tag} = in_myr(h_{tag}) * 0.1 *
    sum(i in range(0,2), sum(w in gauss_legendre_8,
        w["weight"] * integrand_{tag}(1.8 + 0.1*(2*i+1+w["node"]))))
claim match_{tag}: abs(duration_{tag} - 680) < 0.00001
  expect conditional_result
  by interval_enclosure
"""
    )


def content(out):
    models = {**menu(), **forms()}
    text = [SOURCE_TEXT]
    points = {}
    for name in ("des", "des_step"):
        for section, p in (("fits", "p"), ("roots", "b")):
            for row in read(out, section + "/" + name):
                points[name, row["model"]] = [
                    float(row[p + str(k)]) for k in range(1, int(row["k"]))
                ]
    records = {}
    for row in read(out, "age_witnesses"):
        if row["selection"] != "fixed":
            continue
        name, key = row["panel"], row["model"]
        tag = name + "_" + key
        t = np.array([float(row["H0"]), *points.pop((name, key))])
        if abs(models[key].elapsed(t) - 0.68) > 1e-10:
            raise ValueError("scale mismatch")
        text.append(
            duration_claim(models[key], t, tag)
            + f"""theory clock_{tag} {{
  predict cc.bc03_rate(z) = h_{tag} * (1 km/s/Mpc) / r_{tag}(z)
    assuming regime.relative_clocks, calibration.cc_bc03, regime.stellar_clock
}}
compare rates_{tag}: moresco_2020_cc15 ~ clock_{tag}
  assuming regime.stellar_clock, calibration.cc_bc03
  accept chi2 <= 25
  expect compared
  by gaussian_ldlt
"""
        )
        records[tag] = row
    return "\n".join(text), records


def run(args):
    code, records = content(args.out)
    base = args.scratch.resolve()
    base.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve()
    source = base / "matches.plumb"
    file = base / "proof" / "receipt.json"
    if args.replay:
        if source.read_text() != code:
            raise ValueError("changed clock inputs")
    else:
        if any(base.iterdir()):
            raise ValueError("fresh destination required")
        source.write_text(code)
        call(base, binary, "lock", ".")
        call(
            base,
            binary,
            "check",
            source.name,
            "--locked",
            "--offline",
            "--out",
            "proof",
        )
    call(base, binary, "lock", "--check", ".")
    call(base, binary, "replay", file, "--target", source.name, "--offline")
    receipt = json.loads(file.read_text(), object_pairs_hook=unique)
    table = receipt["body"]["findings"]
    results = []
    for tag, r in records.items():
        result = table.pop("match_" + tag)
        point = table.pop("rates_" + tag)
        if (
            result["disposition"]["outcome"]["outcome"] != "conditional_result"
            or point["disposition"]["outcome"]["outcome"] != "compared"
        ):
            raise ValueError("common clock check")
        c = point["measures"]["chi2"]
        lo, hi = [
            float(Fraction(c[k] if isinstance(c, dict) else c)) for k in ("lo", "hi")
        ]
        if max(abs(float(r["clock_chi2"]) - b) for b in (lo, hi)) > 1e-6:
            raise ValueError("clock score mismatch")
        results.append(
            [
                r["panel"],
                r["model"],
                r["H0"],
                r["cost"],
                r["clock_chi2"],
                lo,
                hi,
                receipt["envelope"]["body_sha256"],
            ]
        )
    if table:
        raise ValueError("extra claims")
    with tempfile.TemporaryDirectory() as tmp:
        dest = args.out / "age_native.csv"
        target = Path(tmp) / dest.name if args.replay else dest
        write(target, "panel model H0 cost clock_chi2 low high body_sha256", results)
        if target.read_bytes() != dest.read_bytes():
            raise ValueError("changed receipts")
    print("common duration", len(results))


if __name__ == "__main__":
    run(options(extra))
