"""Replace the two local velocity tests by one published reduction at a time."""

import numpy as np

from growth_intersection import CUTS
from matter_limit import DATA, GRID, reduce
from regular import amplitude
from releases import options, write


def ranges(blocks, ray, path):
    rest = {k: v for k, v in blocks.items() if k not in {"desi", "said"}}
    status, lower, upper, a, b = amplitude(rest, ray, CUTS)
    if status != "inside":
        raise ValueError("base separation")
    for name, _, _, _, z, y, lo, hi, extra, *_ in DATA:
        G = path[np.searchsorted(GRID, z), 2]
        if G <= 0:
            raise ValueError("velocity normalization")
        for policy, budget, width in (
            ("nominal", CUTS["said"], 0),
            ("plus_width", CUTS["said"], extra),
            ("three", 9.0, extra),
        ):
            vmin = (y - lo * np.sqrt(budget) - width) / G
            vmax = (y + hi * np.sqrt(budget) + width) / G
            L, U = max(lower, vmin), min(upper, vmax)
            gap = max(
                0,
                lower * G - y - hi * np.sqrt(budget) - width,
                y - lo * np.sqrt(budget) - width - upper * G,
            )
            yield [
                name,
                policy,
                G,
                lower,
                upper,
                vmin,
                vmax,
                L,
                U,
                a if L == lower else name,
                b if U == upper else name,
                "inside" if U >= L else "conflict",
                gap,
            ]


def run(a):
    rows = []
    for (
        s,
        _t,
        _A,
        _d,
        _I,
        _L,
        _age,
        _err,
        _diff,
        path,
        _norm,
        _q,
        ray,
        blocks,
    ) in reduce(a):
        rows.extend([s, *row] for row in ranges(blocks, ray, path))
    write(
        a.out / "matter_variants.csv",
        "history data rule G base_low base_high velocity_low velocity_high low high lower_test upper_test result needed_shift",
        rows,
    )


if __name__ == "__main__":
    run(options())
