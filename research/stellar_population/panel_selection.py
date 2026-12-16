"""Selection sensitivity inside the released catalogue, never a completeness estimate."""

from dataclasses import dataclass
from fractions import Fraction as F

import numpy as np

from panel_rows import HOSTS, STEP, WEIGHTS, Panel, packed, require

SHARES = np.array(WEIGHTS, dtype=float)
LIMIT, DEEPER = 26.57, 26.61
FIELD = float(STEP) * (np.arange(len(HOSTS)) < 9)


def counts(group, mask):
    n = np.bincount(group[mask], minlength=len(HOSTS))
    require(len(n) == len(HOSTS) and min(n) > 0, "empty or unknown host")
    return n


def weights(group, mask):
    n = counts(group, mask)
    result = tuple(w / int(k) for w, k in zip(WEIGHTS, n, strict=True))
    rows = tuple(
        result[g] if inside else F(0) for g, inside in zip(group, mask, strict=True)
    )
    require(sum(rows) == 0 and sum(map(abs, rows)) == 2, "shared loading")
    return rows


def means(group, mask, value):
    return np.bincount(group[mask], weights=value[mask], minlength=len(HOSTS)) / counts(
        group, mask
    )


def intervals(h, group, mask):
    """Half-open ranges of one common H limit, first for counts, then for IDs."""
    n = counts(group, mask)
    low, high = -np.inf, np.inf
    for i, k in enumerate(n):
        x = np.sort(h[group == i])
        low = max(low, x[k - 1])
        if k < len(x):
            high = min(high, x[k])
    # If an accepted and rejected row tie, the interval is empty.
    ids = (max(h[mask]), min(h[~mask], default=np.inf))
    return (low, high), ids


@dataclass(frozen=True)
class Trial:
    before: np.ndarray
    after: np.ndarray
    physical: np.ndarray
    calibration: np.ndarray
    matched: np.ndarray

    @property
    def gap(self):
        return float(SHARES @ (self.physical - self.calibration))

    @property
    def matched_gap(self):
        return self.physical - self.matched


def trial(data: Panel, cut):
    before = data.hband <= cut
    after = data.hband - data.signal <= cut
    group = data.group
    r = data.residual
    full = means(group, np.ones(len(group), bool), r)
    physical = full - means(group, after, r - data.signal)
    calibration = full - means(group, before, r) + FIELD
    matched = full - means(group, after, r) + FIELD
    return Trial(before, after, physical, calibration, matched)


def example(data):
    x = trial(data, LIMIT)
    for a, cut in (
        (data.hband, LIMIT),
        (data.hband - data.signal, LIMIT),
        (data.hband, DEEPER),
    ):
        require(min(abs(a - cut)) > 0.005, "print rounding can change membership")
    np.testing.assert_array_equal(data.hband <= DEEPER, x.after)
    np.testing.assert_array_equal(
        counts(data.group, x.before), [27, 18, 21, 53, 251, 21, 33, 15, 33, 9, 30]
    )
    np.testing.assert_array_equal(
        counts(data.group, x.after), [27, 18, 21, 54, 251, 21, 33, 15, 33, 9, 30]
    )
    entering = tuple(np.array(data.labels)[x.before != x.after])
    require(entering == ("r22_1177_N3583_116711",), "wrong entering star")
    require(
        intervals(data.hband, data.group, x.after) == ((26.60, 26.69),) * 2,
        "changed depth interval",
    )
    require(-3.105e-7 < x.gap < -3.104e-7, "nominal gap")
    require(0.00094843 < SHARES @ x.matched_gap < 0.00094844, "matched gap")
    # Recompute every selected estimator with explicit per-star weights.
    for mask, shift, goal in (
        (x.before, FIELD[data.group], x.calibration),
        (x.after, data.signal, x.physical),
        (x.after, FIELD[data.group], x.matched),
    ):
        n = np.asarray(weights(data.group, mask), float)
        ref = np.asarray(weights(data.group, np.ones(len(mask), bool)), float)
        for z in (-0.1, 0.0, 0.1):
            value = ref @ data.residual - n @ (data.residual - shift - z)
            require(
                abs(value - SHARES @ goal) < 8e-14,
                "selected estimator or shared calibration",
            )
    return x


def scan(data):
    # Use a representative within each half-open interval, including the
    # all-selected tail. Tied printed H values always enter together.
    h, shifted = data.hband, data.hband - data.signal
    edges = np.unique(np.r_[h, shifted])
    require(
        len(edges) == len(np.unique(h)) + 476 and min(np.diff(edges)) > 2.9e-6,
        "unexpected event tie or unstable order",
    )
    rows = []
    for lo, hi in zip(edges, np.r_[edges[1:], np.inf], strict=True):
        cut = lo + (hi - lo) / 2 if np.isfinite(hi) else lo + 1.0
        if np.count_nonzero(np.bincount(data.group[h <= cut])) != len(HOSTS):
            continue
        x = trial(data, cut)
        n, ids = intervals(h, data.group, x.after)
        changed = int(x.after.sum() - x.before.sum())
        same_counts, same_ids = n[0] < n[1], ids[0] < ids[1]
        if same_counts:
            np.testing.assert_array_equal(
                counts(data.group, h <= n[0]), counts(data.group, x.after)
            )
        if same_ids:
            require(same_counts, "IDs imply identical counts")
            np.testing.assert_array_equal(h <= ids[0], x.after)
        rows.append(
            (
                lo,
                hi,
                int(x.before.sum()),
                changed,
                x.gap,
                *n,
                *ids,
                int(same_counts),
                int(same_ids),
            )
        )
    return rows


def sensitivity(data):
    rows = scan(data)
    changed = [r for r in rows if r[3]]
    count = sum(r[-2] for r in changed)
    ids = sum(r[-1] for r in changed)
    low, high = min(r[4] for r in rows), max(r[4] for r in rows)
    require((len(rows), len(changed), count, ids) == (253, 248, 177, 177), "depth scan")
    require(
        -0.02861734 < low < -0.02861733 and 0.02879671 < high < 0.02879672,
        "scan extrema",
    )
    # Require an open range of cuts with more than half a printed bin of
    # clearance to each edge. Exclude intervals exactly one bin wide.
    stable = [r for r in changed if r[1] - r[0] > 0.010000001]
    stable_ids = sum(r[8] - r[7] > 0.010000001 for r in stable)
    require((len(stable), stable_ids) == (37, 28), "rounding-stable masks")
    print(
        f"Depth scan: {len(rows)} intervals with all hosts, {len(changed)} changed, "
        f"{count} reproducible count vectors, {ids} reproducible ID sets"
    )
    print(
        f"  Physical minus field-step contrast across cuts: [{low * 1e3:.6f}, {high * 1e3:.6f}] mmag"
    )
    return packed(
        "lower upper nominal added gap_mag count_lo count_hi id_lo id_hi same_counts same_ids",
        ([f"{x:.12f}" if isinstance(x, float) else x for x in r] for r in rows),
    )
