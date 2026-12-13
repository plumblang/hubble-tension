"""Conditional bounds for explicitly specified shifts, independent of the Boltzmann solver."""

import argparse
import csv
import json
import subprocess
import sys
import tempfile
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
from pathlib import Path
from string import Template

from solvers import HERE, ROOT, locked, pinned_inputs, require

AXES = ("BGS_V", "LRG1_M", "LRG1_H", "LRG2_M", "LRG2_H", "LRG3+ELG1_M", "LRG3+ELG1_H",
        "ELG2_M", "ELG2_H", "QSO_M", "QSO_H")
HEADER = ("run", "point", "injection", "flags", *AXES, "chi2_if_lya_unshifted")
RUNS = ("base", "fine", "class_rec", "camb", "camb_fine", "sine")
Interval = locked.Interval


def hull(records):
    # The display quantum is 10^-6 percentage points. Round both limits away from zero.
    vectors = {}
    for record in records:
        require(len(record) == len(HEADER), "missing tracer or extra column")
        run, point, mode = record[:3]
        if point != "ede":
            continue
        require((run, mode) not in vectors, "duplicate EDE injection")
        vectors[run, mode] = [Q(x)/100 for x in record[4:-1]]
    require(set(vectors) == set(product(RUNS, ("full", "wiggles", "response", "bias"))),
            "missing or unexpected EDE injection")
    pad, scale = Q(1, 200_000_000), 100_000
    bounds = []
    for axis in zip(*vectors.values(), strict=True):
        lo = Q(floor(min(0, min(axis)-pad)*scale), scale)
        hi = Q(ceil(max(0, max(axis)+pad)*scale), scale)
        require(-1 < lo <= hi < 1, "bad shift range")
        bounds.append((lo, hi))
    return bounds


def worst(rows, cov, distances, rd, box):
    require(len(box) == len(rows) == 13, "no Ly-alpha shift assumption")
    total, witness = Interval(Q(0), Q(0)), []
    for block in locked.BLOCKS:
        corners = []
        for shifts in product(*(box[i] for i in block)):
            residual = []
            for i, shift in zip(block, shifts, strict=True):
                x = distances[i].scale((1+shift)/rd)
                residual.append(Interval(x.lo-rows[i][2], x.hi-rows[i][2]))
            corners.append((locked.block_score(block, residual, cov), shifts))
        winner, values = max(corners, key=lambda x: x[0].lo)
        total += Interval(winner.lo, max(s.hi for s, _ in corners))
        witness.extend(values)
    return total, witness


def margins(inputs, bounds):
    case, rows, cov, gl8, cut = inputs
    sides = [locked.distances(rows, case.params, gl8, side) for side in (False, True)]
    distances = [Interval(*s) for s in zip(*sides, strict=True)]
    require(len(bounds) == 11, "expected six galaxy and quasar tracers")
    for mode in ("lya", "all"):
        def evaluate(tick):
            e = Q(tick, locked.GRID)
            u = e if mode == "all" else Q(0)
            box = [(lo-u, hi+u) for lo, hi in bounds] + [(-e, e)]*2
            return [worst(rows, cov, distances, rd, box) for rd in case.ends]

        safe, fail = locked.bracket(evaluate, cut)
        for tick in (0, safe, fail):
            for rd, (score, shifts) in zip(case.ends, evaluate(tick), strict=True):
                require(score.hi < cut or score.lo > cut, "straddles conditional budget")
                require(all((x*locked.GRID).denominator == 1 for x in shifts), "off-grid shift")
                yield (mode, locked.decimal(Q(100*tick, locked.GRID), 7, floor),
                       locked.decimal(rd, 7, floor), locked.decimal(score.lo, 10, floor),
                       locked.decimal(score.hi, 10, ceil), *[int(x*locked.GRID) for x in shifts])


def native(plumb, std, inputs, results):
    """Check individual signed corners with the study's original Plumb comparison template."""
    case, rows, _, _, cut = inputs
    template = Template((locked.HERE / "corner.plumb.in").read_text())
    source = ["import baseline.conditional_desi (regime.low_redshift_flat_matter_lambda)",
              "import std.cosmology.expansion"]
    for i, (_, _, rd, lo, hi, *shift) in enumerate(results):
        terms = {"h": "1 / 0", "m": "1 / 0"}
        for (z, role, _), n in zip(rows, shift, strict=True):
            terms[role] = f"({n}) * e" if role == "v" else f"if z == {z} then ({n}) * e else {terms[role]}"
        expected = "compared" if Q(hi) < cut else "conflict declared_budget_exceeded"
        source.append(template.substitute(case=i, hh=case.params["h"], wb=case.params["wb"],
                                         wc=case.params["wc"], nu="flrw_massive_nu(1)", rd=rd,
                                         percent="0.0000001", transverse=terms["m"], radial=terms["h"],
                                         volume=terms["v"], cut=cut, expected=expected))
    with tempfile.NamedTemporaryFile(mode="w", dir=HERE, prefix="margin_", suffix=".plumb") as tmp:
        tmp.write("\n".join(source))
        tmp.flush()
        run = subprocess.run([plumb, "check", tmp.name, "--offline", "--std", std, "--json",
                              "--no-cache"], cwd=ROOT, text=True, capture_output=True, timeout=180)
    require(run.returncode == 0, run.stderr or run.stdout[:2000])
    findings = json.loads(run.stdout, object_pairs_hook=locked.unique)["findings"]
    for i, row in enumerate(results):
        item = findings[f"score_{i}"]
        outcome = item["disposition"]["outcome"]
        require((Q(row[4]) < cut and outcome["outcome"] == "compared") or
                (Q(row[3]) > cut and outcome["outcome"] == "conflict"
                 and outcome["kind"] == "declared_budget_exceeded"), "wrong Plumb disposition")
        value = item["measures"]["chi2"]
        require(item["comparison_inputs"] == case.comparison_inputs
                and Q(row[3]) <= Q(value["lo"]) <= Q(value["hi"]) <= Q(row[4]),
                "Plumb corner mismatch")
    print(f"Plumb checked {len(results)} individual corners", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--plumb", type=Path)
    parser.add_argument("--std", type=Path, default=ROOT.parent / "plumb/std")
    args = parser.parse_args()
    inputs = pinned_inputs(args.raw, args.std)
    with (HERE / "shifts.csv").open() as f:
        reader = csv.reader(f)
        require(tuple(next(reader)) == HEADER, "shift axes changed")
        results = list(margins(inputs, hull(reader)))
    if args.plumb:
        native(args.plumb, args.std.resolve(), inputs, results)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("extra", "radius_pct", "rd_Mpc", "max_lo", "max_hi", *AXES, "Lya_H", "Lya_M"))
    out.writerows(results)


if __name__ == "__main__":
    main()
