"""Cross-check all signs by dense inversion and exercise malformed-input refusals."""

import argparse
import csv
import json
import subprocess
from fractions import Fraction as Q
from itertools import product
from math import lcm
from pathlib import Path
from string import Template
from tempfile import NamedTemporaryFile
from unittest.mock import patch

import check_transfer as check
from check_transfer import require


def inverse(matrix):
    n = len(matrix)
    aug = [row + [Q(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = [x / aug[i][i] for x in aug[i]]
        for j in range(n):
            if j != i:
                aug[j] = [x - aug[j][i] * y for x, y in zip(aug[j], pivot, strict=True)]
        aug[i] = pivot
    return [row[n:] for row in aug]


def exhaustive(precision, residuals):
    # Put all products over one denominator before the 8192-corner loop.
    terms = [(i, j, [w * x * y for x in residuals[i] for y in residuals[j]])
             for i, row in enumerate(precision) for j, w in enumerate(row) if w]
    den = lcm(*(x.denominator for _, _, values in terms for x in values))
    integers = [(i, j, [int(x * den) for x in values]) for i, j, values in terms]
    best, signs = max((sum(values[2 * s[i] + s[j]] for i, j, values in integers), s)
                      for s in product((0, 1), repeat=13))
    return Q(best, den), "".join("-+"[s] for s in signs)


def native_cases(binary, std, points, cut, rows, results):
    template = Template((check.HERE / "corner.plumb.in").read_text())
    source = ["import baseline.conditional_desi (regime.low_redshift_flat_matter_lambda)",
              "import std.cosmology.expansion"]
    for i, row in enumerate(results):
        params = points[row["theory"]].params
        shifts = {"m": "1 / 0", "h": "1 / 0"}
        for (z, kind, _), sign in zip(rows, row["signs"], strict=True):
            shift = {"0": "0", "-": "-e", "+": "e"}[sign]
            shifts[kind] = shift if kind == "v" else f"if z == {z} then {shift} else {shifts[kind]}"
        expected = "compared" if Q(row["chi2_hi"]) < cut else "conflict declared_budget_exceeded"
        source.append(template.substitute(
            case=i, hh=params["h"], wb=params["wb"], wc=params["wc"],
            nu=params.get("wnu", "flrw_massive_nu(1)"), rd=row["ruler_Mpc"],
            percent=row["shift_percent"], transverse=shifts["m"], radial=shifts["h"],
            volume=shifts["v"], cut=cut, expected=expected))
    with NamedTemporaryFile(mode="w", dir=check.HERE, prefix="corners_", suffix=".plumb") as tmp:
        tmp.write("\n".join(source))
        tmp.flush()
        run = subprocess.run([binary, "check", tmp.name, "--json", "--offline", "--std", std,
                              "--no-cache"], cwd=check.ROOT, capture_output=True, text=True)
    require(run.returncode == 0, run.stderr or run.stdout[:2000])
    findings = json.loads(run.stdout, object_pairs_hook=check.unique)["findings"]
    for i, row in enumerate(results):
        finding = findings[f"score_{i}"]
        outcome = finding["disposition"]["outcome"]
        require(finding["comparison_inputs"] == points[row["theory"]].comparison_inputs,
                f"native case {i} uses different DESI inputs")
        require((Q(row["chi2_hi"]) < cut and outcome["outcome"] == "compared") or
                (Q(row["chi2_lo"]) > cut and outcome["outcome"] == "conflict"
                 and outcome["kind"] == "declared_budget_exceeded"), f"unexpected native outcome {i}")
        score = finding["measures"]["chi2"]
        lo, hi = Q(score["lo"]), Q(score["hi"])
        require(Q(row["chi2_lo"]) <= lo <= hi <= Q(row["chi2_hi"]),
                f"native score {i} outside printed interval: {score}")
    print(f"Plumb verified {len(results)} fixed corners")


def check_results(upstream, std, pins, rows, cov, binary):
    calculated = "\n".join(check.calculate(upstream, std)) + "\n"
    require(calculated.encode() == (check.HERE / "results.csv").read_bytes(), "changed results")
    results = list(csv.DictReader(calculated.splitlines()))
    study = check.locked(check.ROOT, "plumb.lock", check.STUDY_LOCK)
    points = {name: check.point(name, check.ROOT, study, pins) for name in check.POINTS}
    if binary:
        native_cases(binary, std, points, check.budget(check.ROOT, study), rows, results)
    precision = inverse(cov)
    gl8 = check.quadrature(std, pins)
    for name, point in points.items():
        bounds = [check.distances(rows, point.params, gl8, side) for side in (False, True)]
        mid = [(a + b) / 2 for a, b in zip(*bounds, strict=True)]
        cases = [row for row in results if row["theory"] == name]
        require([Q(r["ruler_Mpc"]) for r in cases] == list(point.ends) * 3,
                "missing ruler endpoint")
        shifts = [Q(r["shift_percent"]) / 100 for r in cases]
        require(shifts[:2] == [0, 0] and shifts[2] == shifts[3] > 0
                and shifts[4] == shifts[5] == shifts[2] + Q(1, 10**9), "wrong grid bracket")
        require(max(Q(r["chi2_hi"]) for r in cases[:4]) < 25
                < max(Q(r["chi2_lo"]) for r in cases[4:]), "missing pass or conflict")
        for r, e in zip(cases[2:], shifts[2:], strict=True):
            rd = Q(r["ruler_Mpc"])
            residuals = [[d * factor / rd - y for factor in (1 - e, 1 + e)]
                         for d, (_, _, y) in zip(mid, rows, strict=True)]
            score, signs = exhaustive(precision, residuals)
            require(signs == r["signs"] and Q(r["chi2_lo"]) <= score <= Q(r["chi2_hi"]),
                    f"{name}: dense all-corner check failed")
        print(f"{name}: both endpoints, last pass and next conflict verified")


def refuse(message, function, *args):
    try:
        function(*args)
    except ValueError as exc:
        require(message in str(exc), f"unexpected refusal: {exc}")
    else:
        raise ValueError(f"accepted malformed input: {message}")


def malformed(upstream, std, pins, cov):
    for i, j, value, message in [(0, 1, Q("1e-30"), "cross-block"),
                                  (1, 2, Q(1), "SPD"), (3, 4, Q(0), "SPD")]:
        broken = [row.copy() for row in cov]
        broken[i][j] = broken[j][i] = value
        refuse(message, check.check_covariance, broken)
    broken = [row.copy() for row in cov]
    broken[3][4] = Q(-1)
    refuse("asymmetric", check.check_covariance, broken)
    refuse("13x13", check.check_covariance, cov[:-1])
    refuse("duplicate JSON", check.unique, [("value", 1), ("value", 2)])
    refuse("SHA-256", check.pinned, upstream / "desi_gaussian_bao_ALL_GCcomb_cov.txt", check.MEAN)

    # Exercise row validation even after bypassing the first byte-pin check.
    read = check.pinned

    def swap_forest(path, digest):
        text = read(path, digest)
        if digest == check.MEAN:
            parts = text.splitlines()
            parts[-2:] = reversed(parts[-2:])
            return "\n".join(parts)
        return text

    with patch.object(check, "pinned", swap_forest):
        refuse("mismatched release row lya", check.release, upstream, std, pins)

    def alter_variance(path, digest):
        text = read(path, digest)
        return text.replace("5.78998687e-03", "5.78998688e-03") if digest == check.COV else text

    with patch.object(check, "pinned", alter_variance):
        refuse("covariance mismatch", check.release, upstream, std, pins)

    name = "jhaveri_scalar"
    path = check.ROOT / "research/boltzmann_points/receipts" / name / "receipt.json"
    receipt = json.loads(path.read_text(), object_pairs_hook=check.unique)
    receipt["body"]["backend_point"]["quantities"]["ruler"]["print_error"] = "0"
    with patch.object(Path, "read_text", return_value=json.dumps(receipt)):
        refuse("changed receipt body", check.point, name, check.ROOT, {}, pins)
    study = check.locked(check.ROOT, "plumb.lock", check.STUDY_LOCK)
    scope = (check.ROOT / "baseline/conditional_desi.plumb").read_bytes()
    with patch.object(Path, "read_bytes", return_value=scope.replace(b"<= 25", b"<= 26")):
        refuse("SHA-256", check.budget, check.ROOT, study)
    print("Malformed covariance, axis order, pins, duplicate keys, scope and ruler drift refused")


def arithmetic():
    for degree in (2, 3):
        for x in (Q(0), Q(1), Q(2), Q(1, 10**114), Q(125, 27), Q(10**60)):
            lo, hi = (check.root_bound(x, degree, side) for side in (False, True))
            require(lo**degree <= x <= hi**degree and 0 <= hi - lo <= Q(1, 10**30),
                    "invalid directed rounding")

    def ambiguous(tick):
        v = Q(50 * tick, check.GRID)
        return [(check.Interval(v - 1, v + 1), "")]

    refuse("unresolved grid point", check.bracket, ambiguous, Q(25))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path)
    parser.add_argument("--std", type=Path, default=check.ROOT.parent / "plumb/std")
    parser.add_argument("--plumb", help="also check fixed corners with a Plumb executable")
    args = parser.parse_args()
    arithmetic()
    pins = check.locked(args.std, "lock.json", check.STD_LOCK)
    rows, cov = check.release(args.upstream, args.std, pins)
    check_results(args.upstream, args.std.resolve(), pins, rows, cov, args.plumb)
    malformed(args.upstream, args.std, pins, cov)


if __name__ == "__main__":
    main()
