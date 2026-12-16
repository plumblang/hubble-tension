"""Test a candidate variance decomposition without using any SN magnitudes."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal as D
from math import isqrt
from pathlib import Path

import numpy as np

from direct import calibrate, cap_axis, check, fit, pair
from project import axes, table
from release import HERE, permutation, read, require
from verify import Replay, verify_claims

CELL = D("1e-8")
VPEC = D("0.00005")
STEP = D("0.0025")


def cell(value):
    exact = D(str(value))
    require(exact.is_finite() and exact > 0 and exact % CELL == 0, "matrix diagonal")
    return exact


def grid(d, half, total):
    """Solve the squared rounding inequalities for a nonnegative integer."""
    require(d > half > 0 and total >= 0, "invalid plotting cell")
    lo, hi = (((d + s * half) ** 2 - total) / CELL for s in (-1, 1))
    if hi < 0:
        return None
    k = isqrt(int(hi))
    if k * k < lo:
        return None
    require(k == 0 or (k - 1) ** 2 < lo, "ambiguous grid")
    return k


def upper(d, half, p, st, *, vpec=VPEC):
    return st + CELL - (d - half) ** 2 + (p + vpec) ** 2


@dataclass(frozen=True)
class Curve:
    i: int
    host: int
    d: D
    half: D
    p: D
    s: D
    t: D
    k: int
    residual: D
    maximum: D
    positional: D

    def cap(self, mode):
        st = {
            "candidate": self.s + self.t,
            "any": self.maximum,
            "positional": self.positional,
        }
        return upper(self.d, self.half, self.p, st[mode])


def curves(data, order):
    np.testing.assert_array_equal(np.sort(order), np.arange(1701))
    redshift = [D(r["zHD"]) for r in data.rows]
    stat, total = (
        [cell(v) for v in data.matrices[tag].diagonal()]
        for tag in ("STATONLY", "STAT+SYS")
    )
    groups = defaultdict(list)
    for i, z in enumerate(redshift):
        require(redshift[order[i]] == z, "changed redshift")
        groups[z].append(stat[i] + total[i])
    rows = []
    matches = 0
    for i, host in zip(data.indices, data.incidence.argmax(axis=1), strict=True):
        row = data.rows[i]
        d = D(row["m_b_corr_err_DIAG"])
        half = D(5).scaleb(d.adjusted() - 6)
        p = D(row["m_b_corr_err_VPEC"])
        require(p >= 0 and p % D("0.0001") == 0, "peculiar velocity grid")
        j = order[i]
        matches += grid(d, half, total[i]) is not None
        k = grid(d, half, total[j])
        require(k is not None, f"missing square for row {i}")
        r = stat[j] - k**2 * CELL + p**2
        rows.append(
            Curve(
                i,
                host,
                d,
                half,
                p,
                stat[j],
                total[j],
                k,
                r,
                max(groups[redshift[i]]),
                stat[i] + total[i],
            )
        )
    require(matches == 62, "positional grid control")
    return rows


def reduce_hosts(rows, key):
    return [min((r for r in rows if r.host == h), key=key) for h in range(37)]


def candidate_matrix(data, order, rows):
    minima = [r.residual for r in reduce_hosts(rows, lambda r: r.residual)]
    require(len(set(minima)) == 37 and min(minima) > 0, "host minima")
    extras = [(r.residual - minima[r.host]) / STEP for r in rows]
    require(all(x in range(4) for x in extras), "extra variance pattern")
    counts = [extras.count(j) for j in range(4)]
    require(counts == [56, 9, 10, 2], "different extra counts")
    a = order[data.indices]
    s = data.matrices["STATONLY"][np.ix_(a, a)]
    z = data.incidence.argmax(axis=1)
    first = [np.flatnonzero(z == h)[0] for h in range(37)]
    c = s[np.ix_(first, first)].copy()
    np.fill_diagonal(c, np.array(minima, dtype=float))
    same = z[:, None] == z
    np.testing.assert_array_equal(s[~same], c[np.ix_(z, z)][~same])
    events = np.array(data.events)
    different = np.triu(same & (events[:, None] != events), 1)
    i, j = np.where(different)
    require(
        len(i) == 12
        and set(z[i])
        == {data.hosts.index(h) for h in ("N1448", "N3147", "N5468", "N5643")},
        "event pairs",
    )
    for left, right in zip(i, j, strict=True):
        require(
            abs(cell(s[left, right]) - 2 * minima[z[left]]) == CELL, "same-host pair"
        )
    np.linalg.cholesky(c)
    print("77 grid matches vs 62 positional, extra counts", counts)
    print(
        "12 distinct-event same-host pairs one print unit from twice the host minimum"
    )
    return c


def cap_test(data, rows, g):
    caps = {}
    for mode, count in [("candidate", 8), ("any", 7)]:
        selected = reduce_hosts(rows, lambda r: r.cap(mode))
        cap = np.array([float(r.cap(mode)) for r in selected])
        bad = np.where(cap < g.diagonal())[0]
        require(len(bad) == count, "different deficit count")
        caps[mode] = cap
        print(
            mode,
            "below released GLS",
            [(data.hosts[h], int(selected[h].i)) for h in bad],
        )
        if mode == "any":
            require(
                {selected[h].i for h in bad} == {84, 108, 116, 119, 123, 147, 217},
                "different bounding curves",
            )
            h = data.hosts.index("N7329")
            require(selected[h].cap(mode) == D("0.01369503449375"), "N7329 cap")
            check("N7329 minimum", g[h, h], 0.01370433939487, 1e-13)

    def exact(r):
        return upper(r.d, r.half, r.p, r.s + r.t, vpec=0)

    require(
        all(exact(r) < g[r.host, r.host] for r in reduce_hosts(rows, exact)),
        "exact VPEC control",
    )
    require([r.i for r in rows if r.cap("positional") < 0] == [11, 76], "negative caps")
    return caps["candidate"]


def study(data, order, rows):
    c = candidate_matrix(data, order, rows)
    cal = calibrate(data, order)
    for m in cal.ceilings.values():
        np.linalg.cholesky(m - c)
    original, trial = fit(data), fit(data, prior_sd=0.023)
    g, g23 = (m.gls @ m.noise @ m.gls.T for m in (original, trial))
    cap = cap_test(data, rows, g)
    delta = g.diagonal() - c.diagonal()
    check(
        "released gap", [min(delta), max(delta)], [1.34140478e-5, 2.86692748e-5], 1e-13
    )
    check("trial discrepancy", abs((g23 - c).diagonal()).max(), 1.824484e-8, 1e-13)
    for m in (g, g23, trial.covariance):
        require(np.linalg.eigvalsh(c - m)[0] < -5e-8, "no longer indefinite")
    print("Trial diagonal max error", abs((g23 - c).diagonal()).max(), "mag^2")
    print("Most negative eigenvalue of trial excess", np.linalg.eigvalsh(c - g23)[0])
    axis = cap_axis(trial, cap)
    bounds = pair(data, trial, cal, axis) @ cal.weights
    print("Trial on candidate axes with continuous upper limits", *bounds, "mag")
    check("trial response limits", bounds, [0.045143268758, 0.047327074965], 1e-10)
    return c, g, g23


def stage(directory, rows, c, g, g23):
    directory.mkdir()
    keys = [f"r{r.i}" for r in rows]
    widest = reduce_hosts(rows, lambda r: r.cap("any"))
    candidate = reduce_hosts(rows, lambda r: r.cap("candidate"))
    cols = {
        name: [getattr(r, name) for r in rows]
        for name in ("d", "half", "p", "s", "t", "k", "maximum", "positional")
    }
    cols.update(
        {
            "minimum": [c[r.host, r.host] for r in rows],
            "bound": [g[r.host, r.host] for r in rows],
            "trial": [g23[r.host, r.host] for r in rows],
            "selected": [int(r in candidate) for r in rows],
            "wide": [int(r in widest) for r in rows],
        }
    )
    (directory / "curves.csv").write_text(table(keys, cols))
    (directory / "curves.json").write_text(axes(keys, "curve"))
    (directory / "diagonal.plumb").write_bytes(
        (HERE / "diagonal.plumb.in").read_bytes()
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("plumb", "r22", "pp", "work"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    data = read(args.r22, args.pp)
    order = permutation()
    rows = curves(data, order)
    matrices = study(data, order, rows)
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=False)
    root = work / "test"
    stage(root, rows, *matrices)
    for replay in (False, True):
        run = Replay(args.plumb.resolve(), work, replay)
        if not replay:
            run.run(root, "lock")
        body = run.receipt(root, "variance", "check", "diagonal.plumb")
        verify_claims(
            body,
            {
                "grid": "conditional_result",
                "extra_terms": "conditional_result",
                "caps": "conditional_result",
                "same_inputs": "conflict",
                "positional": "conflict",
                "negative_extra": "domain_violation",
            },
        )
    print("Plumb variance diagnostic and controls replayed")


if __name__ == "__main__":
    main()
