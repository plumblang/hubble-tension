"""Verify all galaxy-kernel dual limits with directed integer rounding."""

from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt

from cluster_fit import table
from galaxy_bounds import POS, Link, floor_data, links
from galaxy_windows import cells, fid
from radial_graph_proof import accepted
from radial_network import FIDS, SPEED
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Rate r=1/H, normalized to 1 at z=0.7 (ratios) or 0.51 (floor).
-- On adjacent nodes in x=1+z impose (x_i/x_j)^2 r_i <= r_j <= r_i.
-- The two positive weight arrays L,H incorporate E_fid(z)/E_fid(zeff).
-- For high target r*, upper data endpoint b and lambda nonnegative,
-- r* <= r* + lambda (b L-H).r on feasible histories. For the low
-- target use the negative expression and the lower endpoint.
-- The left and right terms below are rounded UP by backward induction
-- in galaxy_proof.py. They exclude the normalized anchor coefficient.
-- Plumb checks the signed support bound from those terms and the
-- conversion to a residual in the two native measurement coordinates.
-- Pair counts, weight reduction, dual search, integer induction and
-- slope premises are external. No inference about the actual estimator.
-- 'outer' includes variation inside the half-milliredshift cells.
"""
D = 10**21
EPS = Q(2, 10**9)


def ceil_div(a, b):
    return -((-a) // b)


def root(f):
    k = isqrt(f.numerator * D**2 // f.denominator)
    if not k * k * f.denominator <= f.numerator * D**2 < (k + 1) ** 2 * f.denominator:
        raise ValueError("square root")
    return k


def kernel(out):
    data = defaultdict(list)
    for row in table(out / "galaxy_windows.csv"):
        for tag in ("center", "path"):
            k = row["sample"], row["mode"], tag
            if int(row["index"]) != len(data[k]):
                raise ValueError("order")
            data[k].append(Q(row[tag]))
    cache = {}

    def get(name, mode, tag, z):
        key = name, mode, tag, z
        if key in cache:
            return cache[key]
        grid = cells(name)
        w = data[name, mode, tag]
        if min(w) < 0 or len(grid) != len(w) + 1 or sum(w) <= 0:
            raise ValueError("weights")
        om = Q(str(fid(name)))
        start = round(grid[0] * POS) + 1
        den = 1 + om * ((1 + Q(str(z))) ** 3 - 1)
        ans = {}
        total = sum(w)
        for i, v in enumerate(w):
            if not v:
                continue
            j = POS + start + i * 2
            f = (1 + om * (Q(j, POS) ** 3 - 1)) / den
            a = root(f * (v / total) ** 2)
            ans[j] = a
        cache[key] = ans
        return ans

    return get


def coeff(a, b, left, right):
    # w_i is between its scaled integer and that integer plus one.
    z = {}
    for x, t in ((left, a), (right, b)):
        t = Q(t)
        u, v = t.numerator, t.denominator
        for i, w in x.items():
            z[i] = z.get(i, 0) + ceil_div(u * (w + int(u > 0)), v)
    return z


def fold(c, anchor):
    def side(nodes, forward):
        partial = 0
        prev = anchor
        for x in [*nodes, anchor]:
            if (partial > 0) == forward:
                partial = ceil_div(partial * x * x, prev * prev)
            if x != anchor:
                partial += c[x]
            prev = x
        return Q(partial, D)

    l = side(sorted(x for x in c if x < anchor), True)
    r = side(sorted((x for x in c if x > anchor), reverse=True), False)
    return l, Q(c.get(anchor, 0), D), r


def report(tag, c, anchor, bound, conditions):
    l, m, r = fold(c, anchor)
    if l + m + r >= bound:
        raise ValueError((tag, float(l + m + r - bound)))
    check = f"({lit(l)})+({lit(m)})+({lit(r)}) < ({lit(bound)})"
    return accepted(tag, " and\n    ".join([*conditions, check]))


def pad(L):
    a, b = [POS + round(cells(name)[0] * POS) for name in (L.left, L.right)]
    return Q((a + 1) * (b + 1), a * b) ** 2


def source(a):
    get = kernel(a.out)
    obs = {v.name: v for v in links(a)}
    output = [HEADER]
    rows = table(a.out / "galaxy_bounds.csv")
    for row in rows:
        L = obs[row["link"]]
        kind = row["regime"]
        mode, tag = row["mode"], row["kernel"]
        left, right = get(L.left, mode, tag, L.zl), get(L.right, mode, tag, L.zh)
        p = pad(L) if kind.endswith("outer") else Q(1)
        for sign, key, name, y in ((-1, "lo", "lower", L.lo), (1, "hi", "upper", L.hi)):
            t = Q(str(L.observed if kind.startswith("central") else y)) * p**sign
            lam = Q(row[name + "_lambda"])
            c = coeff(sign * lam * t, -sign * lam, left, right)
            target = 17 * POS // 10
            c[5 * POS // 2] = c.get(5 * POS // 2, 0) + sign * D
            bound = sign * Q(row["target_" + key]) + EPS
            output.append(
                report(
                    f"{L.name}_{mode}_{tag}_{kind}_{key}",
                    c,
                    target,
                    bound,
                    [f"{lit(lam)}>=0", f"{lit(t)}>0"],
                )
            )
    u, h = floor_data(a.out)
    output.append(
        f"def measured(t) = ({lit(u.value)}+t*{lit(u.sd)})*({lit(h.value)}+t*{lit(h.sd)})*{lit(FIDS)}/{lit(SPEED)}\n"
    )
    L = Link("floor", "boss2", "lrg1", 0.51, 0.51, 0, 0, 0)
    floor = table(a.out / "galaxy_floor.csv")
    for row in floor:
        mode, tag = row["mode"], row["kernel"]
        left, right = get(L.left, mode, tag, 0.51), get(L.right, mode, tag, 0.51)
        for sign, key, label in (
            (-1, "min", "padded_narrowest"),
            (1, "max", "padded_widest"),
        ):
            r = Q(row[key]) + sign * EPS
            c = coeff(-sign * r, sign, left, right)
            q = Q(row[label]) + sign * Q(2, 10**7)
            cond = [
                f"{lit(q)}>0",
                f"({sign})*(measured({lit(q)})-{lit(r * pad(L) ** sign)})>0",
            ]
            output.append(
                report(
                    "floor_" + mode + "_" + tag + "_" + key,
                    c,
                    151 * POS // 100,
                    0,
                    cond,
                )
            )
    if len(rows) != 280 or len(floor) != 10:
        raise ValueError("galaxy support coverage")
    return "".join(output)


if __name__ == "__main__":
    a = options(extra)
    proof(a, "galaxies.plumb", source(a), "galaxy_checks.csv")
