"""Conditional DR2 score arithmetic for an explicitly assumed synthetic shift vector."""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from decimal import Decimal
from fractions import Fraction as Q
from pathlib import Path
from string import Template

import artifacts

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "ede_transfer"))
import solvers  # noqa: E402

locked = solvers.locked
LABELS = artifacts.LABELS
CUT = Q(25)


def shifts(directory, assume_unresolved_zero=False):
    result = []
    assumptions = []
    for i, label in enumerate(LABELS):
        path = directory / f"tracer_{i}_cv_analysis.json"
        data = artifacts.validate_analysis(artifacts.read_json(path), i, 12)
        post = data["phases"].get("post")
        if post is None:
            solvers.require(assume_unresolved_zero, f"{label} transfer unresolved")
            result.extend([Q(0)] if i == 0 else [Q(0), Q(0)])
            assumptions.append(f"{label} shifts set to zero")
            continue
        values = post["differential_pct"]
        chosen = values[:1] if i == 0 else values[2:4]
        solvers.require(
            all(v is not None for v in chosen), "missing reconstructed axis"
        )
        result.extend(
            Q(round(float(value) * 10_000_000), 1_000_000_000) for value in chosen
        )
    solvers.require(len(result) == 11, "wrong low-redshift axes")
    return tuple(result) + (Q(0), Q(0)), assumptions + [
        "Ly-alpha H and M shifts set to zero"
    ]


def score(inputs, shift, rd):
    case, rows, covariance, gl8, _ = inputs
    solvers.require(len(shift) == len(rows) == 13, "wrong score axes")
    sides = [locked.distances(rows, case.params, gl8, side) for side in (False, True)]
    distance = [locked.Interval(a, b) for a, b in zip(*sides, strict=True)]
    residual = []
    for d, u, (_, _, y) in zip(distance, shift, rows, strict=True):
        scaled = d.scale((1 + u) / rd)
        residual.append(locked.Interval(scaled.lo - y, scaled.hi - y))
    total = locked.Interval(Q(0), Q(0))
    for block in locked.BLOCKS:
        total += locked.block_score(block, [residual[i] for i in block], covariance)
    return total


def native(plumb, std, inputs, scenarios):
    case, rows, _, _, cut = inputs
    template = Template((HERE / "score.plumb.in").read_text())
    source = [
        "import baseline.conditional_desi (regime.low_redshift_flat_matter_lambda)",
        "import std.cosmology.expansion",
    ]
    identities = []
    for name, shift, rd, interval in scenarios:
        solvers.require(
            interval.hi < cut or interval.lo > cut, "score straddles the native cut"
        )
        solvers.require(
            len(shift) == 13 and not any(shift[11:]), "require zero Ly-alpha shifts"
        )
        numbers = [round(u * 10**9) for u in shift]
        solvers.require(
            all(Q(n, 10**9) == u for n, u in zip(numbers, shift, strict=True)),
            "off-grid native input",
        )
        terms = {"h": "1 / 0", "m": "1 / 0"}
        for (z, role, _), n in zip(rows, numbers, strict=True):
            terms[role] = (
                f"({n}) * e"
                if role == "v"
                else f"if z == {z} then ({n}) * e else {terms[role]}"
            )
        expected = (
            "compared" if interval.hi < cut else "conflict declared_budget_exceeded"
        )
        rd_literal = str(Decimal(rd.numerator) / Decimal(rd.denominator))
        source.append(
            template.substitute(
                case=name,
                hh=case.params["h"],
                wb=case.params["wb"],
                wc=case.params["wc"],
                nu="flrw_massive_nu(1)",
                rd=rd_literal,
                percent="0.0000001",
                transverse=terms["m"],
                radial=terms["h"],
                volume=terms["v"],
                cut=cut,
                expected=expected,
            )
        )
        identities.append((name, interval, expected))
    with tempfile.TemporaryDirectory(prefix="plumb-ede-score-") as scratch:
        stage = Path(scratch)
        (stage / "baseline").mkdir()
        shutil.copyfile(
            ROOT / "baseline/conditional_desi.plumb",
            stage / "baseline/conditional_desi.plumb",
        )
        target = stage / "score.plumb"
        target.write_text("\n".join(source))
        run = subprocess.run(
            [plumb, "check", target, "--offline", "--std", std, "--json", "--no-cache"],
            cwd=stage,
            text=True,
            capture_output=True,
            timeout=180,
        )
    solvers.require(run.returncode == 0, run.stderr or run.stdout[:2000])
    report = json.loads(run.stdout, object_pairs_hook=locked.unique)
    findings = report["findings"]
    expected_keys = {f"score_{name}" for name, _, _ in identities}
    solvers.require(
        set(findings) == expected_keys and len(findings) == len(identities),
        "unexpected score identities",
    )
    solvers.require(
        set(report["expectations"]) == expected_keys
        and all(v is True for v in report["expectations"].values()),
        "unmet native expectation",
    )
    tolerance = Q(1, 10**12)
    largest_rounding = Q(0)
    for name, interval, expected in identities:
        finding = findings[f"score_{name}"]
        outcome = finding["disposition"]["outcome"]
        status = outcome["outcome"]
        solvers.require(status == expected.split()[0], "wrong Plumb disposition")
        if status == "conflict":
            solvers.require(
                outcome["kind"] == "declared_budget_exceeded", "wrong Plumb conflict"
            )
        value = finding["measures"]["chi2"]
        solvers.require(
            finding["comparison_inputs"] == case.comparison_inputs,
            f"{name}: wrong input lineage",
        )
        native_lo, native_hi = Q(value["lo"]), Q(value["hi"])
        rounding = max(Q(0), interval.lo - native_lo, native_hi - interval.hi)
        largest_rounding = max(largest_rounding, rounding)
        solvers.require(
            native_lo <= native_hi and rounding <= tolerance,
            f"{name}: native score differs by {float(rounding):.3e}",
        )
    return dict(
        scenarios=len(identities),
        tolerance_chi2="1e-12",
        largest_rounding_chi2=f"{float(largest_rounding):.3e}",
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("raw", type=Path)
    p.add_argument("--analysis-dir", type=Path, default=HERE / "data/runs")
    p.add_argument("--std", type=Path, default=ROOT.parent / "plumb/std")
    p.add_argument("--plumb", type=Path)
    p.add_argument("--assume-unresolved-zero", action="store_true")
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    inputs = solvers.pinned_inputs(args.raw.resolve(), args.std.resolve())
    shift, assumptions = shifts(args.analysis_dir, args.assume_unresolved_zero)
    zero = (Q(0),) * 13
    zero_qso = shift[:9] + (Q(0), Q(0)) + shift[11:]
    bad = (Q(1, 20),) * 11 + (Q(0), Q(0))
    scenarios = [
        (name + "_" + str(i), vector, rd, score(inputs, vector, rd))
        for name, vector in (
            ("zero", zero),
            ("synthetic", shift),
            ("zero_qso", zero_qso),
            ("wrong", bad),
        )
        for i, rd in enumerate(inputs[0].ends)
    ]
    output = dict(
        shift_fraction=[str(s) for s in shift],
        assumptions=assumptions,
        scenarios=[
            dict(
                name=n,
                rd=str(rd),
                chi2_lo=str(value.lo),
                chi2_hi=str(value.hi),
                extra_assumption=(
                    "QSO H and M shifts set to zero"
                    if n.startswith("zero_qso_")
                    else None
                ),
            )
            for n, _, rd, value in scenarios
        ],
    )
    if args.plumb:
        output["native_checked"] = native(
            args.plumb.resolve(), args.std.resolve(), inputs, scenarios
        )
    rendered = json.dumps(output, indent=2) + "\n"
    if args.out:
        args.out.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
