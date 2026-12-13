"""Check a synthetic recovery switch against the fixed stellar contrast."""

import argparse
import math
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import shutil

import numpy as np

from influence import verify_run
from population import HERE, PANEL, CONTROL, population
from geometric import DEFAULT_SOURCE, ROUNDED


COUNTS = (28, 18, 22, 54, 251, 21, 33, 16, 33)
CONTROL_COUNTS = (9, 30)
RESIDUAL = F("0.450")
CUT = F("0.425")
OLD_COEFFICIENT = F("4.74158880"), F("4.74158881")
FRESH_SLOPE = F("4.11")
RATIO_FLOOR = F("0.8611634")
POINTS = (
    (F("0.048"), F("0.048") * RATIO_FLOOR, 14),
    (F("0.042700001"), F("0.03677167"), 12),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def old_counts(r22):
    names, _, _, _ = population(r22)
    counts = tuple(int(np.count_nonzero(names == h)) for h in PANEL)
    controls = tuple(int(np.count_nonzero(names == h)) for h in CONTROL)
    require(
        counts == COUNTS and controls == CONTROL_COUNTS, "unexpected R22 host counts"
    )
    return counts


def penalty(shares, counts, choice):
    require(len(shares) == len(counts) == len(choice), "host dimension mismatch")
    require(
        all(n > 0 and k >= 0 for n, k in zip(counts, choice, strict=True)),
        "invalid selection counts",
    )
    return sum(
        (
            p * RESIDUAL * k / (n + k)
            for p, n, k in zip(shares, counts, choice, strict=True)
        ),
        F(0),
    )


def ranked_increments(shares, counts, maximum=14):
    terms = []
    for h, (p, n) in enumerate(zip(shares, counts, strict=True)):
        for k in range(1, maximum + 1):
            terms.append((p * RESIDUAL * n / ((n + k - 1) * (n + k)), h, k))
    terms.sort(reverse=True)
    # Each sequence is strictly decreasing, so a selected k-th addition
    # always includes its prerequisites. The top m terms are attainable.
    for m in range(1, maximum + 1):
        selected = {(h, k) for _, h, k in terms[:m]}
        require(
            all((h, j) in selected for h, k in selected for j in range(1, k)),
            "unattainable increment ordering",
        )
    return terms


def minimum_switches(
    shares, counts, physical_lower, physical_upper, threshold, maximum=14
):
    require(physical_lower <= physical_upper, "reversed physical interval")
    terms = ranked_increments(shares, counts, maximum)
    running = F(0)
    for m in range(maximum + 1):
        if physical_upper - running < threshold:
            require(
                m > 0 and physical_lower - (running - terms[m - 1][0]) >= threshold,
                "count changes across physical interval",
            )
            chosen = Counter(h for _, h, _ in terms[:m])
            require(
                penalty(shares, counts, tuple(chosen[h] for h in range(len(counts))))
                == running,
                "increment sum mismatch",
            )
            return m, chosen, running
        if m < maximum:
            running += terms[m][0]
    raise ValueError("switch count exceeds the checked limit")


def verify_toy(counts):
    shares = tuple(F(t, sum(ROUNDED)) for t in ROUNDED)
    require(len(shares) == 9 and sum(shares) == 1, "invalid target shares")
    require(RESIDUAL > CUT, "candidate already recovered")
    results = []
    for c, floor, expected_zero in POINTS:
        lower = c * FRESH_SLOPE / OLD_COEFFICIENT[1]
        upper = c * FRESH_SLOPE / OLD_COEFFICIENT[0]
        require(RESIDUAL - lower < CUT, "candidate not recovered after injection")
        one = tuple(int(h == PANEL.index("N7250")) for h in range(9))
        one_cost = penalty(shares, counts, one)
        require(
            lower > floor and upper - one_cost < floor,
            "one entrant does not cross the fixed-selection floor",
        )
        m, chosen, cost = minimum_switches(shares, counts, lower, upper, F(0))
        require(m == expected_zero, "changed minimum sign-switch count")
        require(
            all(
                RESIDUAL * counts[h] / (counts[h] + k) < F("3.3") * F("0.16")
                for h, k in chosen.items()
            ),
            "clipping stress does not survive",
        )
        require(
            all(
                F("0.12") + RESIDUAL * k / (counts[h] + k) < F("3.3") * F("0.16")
                for h, k in chosen.items()
            ),
            "bulk stress does not survive clipping",
        )
        results.append((c, floor, lower, upper, one_cost, m, chosen, cost))
    return results


def stage(work, replay):
    program = work / "recovery.plumb"
    source = HERE / "recovery.plumb.in"
    if replay:
        require(program.read_bytes() == source.read_bytes(), "unreviewed study module")
    else:
        work.mkdir(parents=True, exist_ok=True)
        require(not any(work.iterdir()), "work directory is not empty")
        shutil.copyfile(source, program)


def outward(value, up=True):
    rounded = (math.ceil if up else math.floor)(value * 10**8)
    return f"{rounded / 10**8:.8f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    require(binary is not None, "supply a Plumb binary")
    results = verify_toy(old_counts(args.r22))
    work = args.work.resolve()
    stage(work, args.replay)
    findings = verify_run(
        work, Path(binary).resolve(), args.source.resolve(), "recovery", args.replay
    )
    require(len(findings) == 8, "unexpected recovery findings")
    for c, floor, lower, upper, one_cost, m, chosen, cost in results:
        hosts = ",".join(f"{PANEL[h]}:{chosen[h]}" for h in sorted(chosen))
        print(
            f"C={float(c):.9f} floor={float(floor):.10f} "
            f"physical=[{outward(lower, False)},{outward(upper)}] "
            f"one-entrant<={outward(upper - one_cost)} "
            f"zero-switches={m} ({hosts}) "
            f"after<={outward(upper - cost)}"
        )
    print("Verified pinned R22 design counts and eight Plumb expectations.")


if __name__ == "__main__":
    main()
