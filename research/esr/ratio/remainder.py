"""Numerical exclusion by exhaustive box subdivision for the outstanding small families."""

from collections import Counter

import numpy as np

from cluster_fit import table
from family import blocks
from joint import Bench
from joint_audit import Contrast
from ratio_boxes import PAD, Field, Survey
from releases import MODELS, options, write
from separation import narrow
from sn_calibration import MAG, catalogs

# isort: split
from histories import basis


class Local:
    def __init__(self, m, d):
        self.Z = narrow(m, basis(d.z, m.p, m.n)[1] / d.coast[:, None])
        self.d = d

    def bounds(self, lo, hi):
        d = self.d
        l, h = (self.Z @ np.r_[1.0, lo], self.Z @ np.r_[1.0, hi])
        c = (l + h) / 2
        diff = np.maximum(0.0, h - l)
        s = np.ones_like(l)
        np.divide(np.log1p(diff / l), diff, out=s, where=diff > 0)
        # Bound ln at every data row by its secant and midpoint tangent.
        ans = []
        for w in (d.w, -d.w):
            slopes = np.where(w > 0, 1 / c, s)
            val = np.where(w > 0, np.log(c) - 1.0, np.log(l) - s * l)
            beta = (w * slopes) @ self.Z
            upper = w @ val + beta[0] + np.maximum(beta[1:] * lo, beta[1:] * hi).sum()
            ans.append(MAG * upper + PAD)
        return -ans[1], ans[0]


class Check:
    def __init__(self, s, des, k):
        self.s = s
        m = MODELS[k]
        self.lo, self.hi, _ = m.box()
        self.k = k
        self.analytic = k in ("stretch", "doubleexp")
        if self.analytic:
            self.lo[0], self.hi[0] = np.log([self.lo[0], self.hi[0]])
            # On the two allowed parameter boxes r(z) is convex. Midpoint
            # and trapezoid sums give lower and upper bounds, respectively.
            knots = np.r_[0.0, s.z]
            count = np.ceil(np.diff(knots) * 320).astype(int)
            self.width = np.repeat(np.diff(knots) / count, count)
            self.stops = np.cumsum(count) - 1
            self.grid = np.cumsum(self.width)
            self.grid[self.stops] = s.z
            self.zz = s.z
            self.F = np.log1p if k == "stretch" else np.asarray
            self.scale = np.array([0.25, 6.0])
        else:
            self.lo, self.hi = self.lo[1:], self.hi[1:]
            self.matrix = np.array([narrow(m, X) for X in basis(s.z, m.p, m.n)])
            self.des = {k: Local(m, d) for k, d in des.items()}
            self.scale = self.matrix[:, :, 1:].max(axis=(0, 1))

    def evaluate(self, lo, hi):
        if self.analytic:

            def inv(z, v):
                return np.exp(-v[0] * np.expm1(v[1] * self.F(z)))

            left = np.r_[0.0, self.grid[:-1]]
            lower = inv((left + self.grid) / 2, hi)
            top = inv(self.grid, lo)
            upper = 0.5 * (top + np.r_[1.0, top[:-1]])
            Y = np.array(
                [
                    [inv(self.zz, hi), np.cumsum(lower * self.width)[self.stops]],
                    [inv(self.zz, lo), np.cumsum(upper * self.width)[self.stops]],
                ]
            )
        else:
            Y = np.stack([self.matrix @ np.r_[1.0, x] for x in [lo, hi]])
        Y[0] -= PAD
        Y[1] += PAD
        Y[0] = np.maximum(0.0, Y[0])
        # The sign-ordered and coefficient-dependent contrasts are tested
        # after all the simpler radial and distance necessities.
        # Wide cells may be retained after checking only necessary projections.
        span = np.max((hi - lo) * self.scale)
        why, _a, _b = self.s.restrict(Y, 0 if span > 0.02 else 6, use_tiles=span <= 0.2)
        if why:
            return why
        if not self.analytic:
            for k, p in self.des.items():
                l, h = p.bounds(lo, hi)
                if p.d.mean - 4.2 * p.d.sigma > h or p.d.mean + 4.2 * p.d.sigma < l:
                    return k
        return ""

    def split(self, lo, hi):
        j = np.argmax((hi - lo) * self.scale)
        mid = lo.copy()
        mid[j] = 0.5 * (lo[j] + hi[j])
        upper = hi.copy()
        upper[j] = mid[j]
        return [(lo, upper), (mid, hi)]

    def search(self, max_nodes=100000, depth=58):
        stack = [("r", self.lo, self.hi)]
        leaves = []
        count = 0
        while stack and count < max_nodes:
            path, lo, hi = stack.pop()
            count += 1
            result = self.evaluate(lo, hi)
            if not result and len(path) <= depth:
                stack.extend(
                    (path + str(j), u, v) for j, (u, v) in enumerate(self.split(lo, hi))
                )
                continue
            leaves.append([self.k, path, result or "open"])
            if not result:
                print("unknown", self.k, path, lo, hi, flush=True)
                break
        ok = not stack and bool(leaves) and leaves[-1][-1] != "open"
        return ok, count, leaves


def run(b):
    s = Survey(b, supplement=True)
    out = b.args.out
    des = dict(zip(("yfive", "dovekie"), map(Contrast, catalogs(b.args)), strict=True))
    limits = {
        r["data"]: float(r["limit"])
        for r in table(out / "family.csv")
        if r["model"] == "lcdm"
    }
    for k, g in blocks(b):
        block = Field.make("radial_" + k, g, limits[k], s.z)
        if not np.array_equal(s.z[block.idx], g.z):
            raise ValueError("radial mapping")
        s.fields.insert(0, block)
    prior = {r["model"] for r in table(out / "separation.csv")}
    models = {
        r["model"] for r in table(out / "menu_refit.csv") if r["result"] == "open"
    }
    rows, cells = [], []
    for k in sorted(models - prior):
        p = Check(s, des, k)
        ok, n, leaves = p.search()
        stats = Counter(v[2] for v in leaves)
        print(
            k,
            ok,
            n,
            len(leaves),
            max(len(r[1]) for r in leaves) - 1,
            stats.most_common(4),
            flush=True,
        )
        rows.append(
            [
                k,
                "covered" if ok else "open",
                n,
                len(leaves),
                max(len(r[1]) for r in leaves) - 1,
                "|".join(sorted(stats)),
            ]
        )
        cells.extend(leaves)
    write(out / "remainder.csv", "model result nodes leaves depth keys", rows)
    write(out / "remainder_cells.csv", "model path obstruction", cells)


if __name__ == "__main__":
    run(Bench(options()))
