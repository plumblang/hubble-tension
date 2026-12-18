"""Propagate measured pair kernels through all slope-bounded rates. No template refit."""

from collections import defaultdict
from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from cluster_fit import table
from galaxy_windows import GRID, WEIGHTS, cells, expansion, fid
from radial_network import FIDS, SPEED, TARGET, inputs
from releases import options, write

# The last three use catalogue selections from a different release.
LINKS = {
    "dr16": ("dr16_bao", "lrg16", "qso16"),
    "dr16rec": ("dr16_bao", "lrg16rec", "qso16"),
    "plus": ("dr16_plus", "lrg16", "qso16"),
    "dr1": ("dr1_vac", "lrg2", "qso"),
    "dr2proxy": ("dr2", "lrg2", "qso"),
    "elgproxy": ("dr2_narrow", "lrg2", "eq2_elg"),
    "qsoproxy": ("dr2_narrow", "lrg2", "eq2_qso"),
}
POS = GRID * 2


def response(out):
    kernels = defaultdict(list)
    for r in table(out / "galaxy_windows.csv"):
        d = kernels[r["sample"], r["mode"]]
        if int(r["index"]) != len(d):
            raise ValueError("bin order")
        d.append([float(r["center"]), float(r["path"])])
    result = {}
    for (name, mode), data in kernels.items():
        k = np.asarray(data)
        g = cells(name)
        if (
            len(k) != len(g) - 1
            or np.min(k) < 0
            or max(abs(k.sum(axis=0) - 1)) > 1.0e-8
        ):
            raise ValueError((name, mode))
        k /= k.sum(axis=0)
        z = (g[1:] + g[:-1]) / 2
        for i, tag in enumerate(("center", "path")):
            result[name, mode, tag] = (z, k[:, i] * expansion(z, fid(name)))
    return result


@dataclass
class Link:
    name: str
    left: str
    right: str
    zl: float
    zh: float
    observed: float
    lo: float
    hi: float


def links(a):
    data = {r["data"]: r for r in table(a.out / "ratios.csv")}
    for name, (source, l, h) in LINKS.items():
        v = data[source]
        yield Link(
            name, l, h, *[float(v[f]) for f in ("z_low", "z_high", "R", "lo95", "hi95")]
        )


def floor_data(out):
    d = inputs(out)[0]
    u, h = d["dr1"][0], d["boss_plus"][1]
    if not h.direct or u.direct or u.z != h.z or u.z != 0.51:
        raise ValueError("floor pair")
    return u, h


def product(u, h, q):
    return (u.value + q * u.sd) * (h.value + q * h.sd) * FIDS / SPEED


def width(u, h, r):
    return abs(brentq(lambda q: product(u, h, q) - r, -20, 20, xtol=1e-14))


def project(kernels, key, z):
    x, w = kernels[key]
    return x, w / expansion(z, fid(key[0]))


def matrix(kernels, obs, mode, tag):
    points = []
    for name, z in ((obs.left, obs.zl), (obs.right, obs.zh)):
        x, w = project(kernels, (name, mode, tag), z)
        points.append((np.rint(x * POS).astype(int), w))
    j = np.unique(
        np.r_[
            points[0][0],
            points[1][0],
            np.rint(np.array(TARGET if obs.name != "floor" else [0.51]) * POS).astype(
                int
            ),
        ]
    )
    c = np.zeros((2, len(j)))
    for i, (t, w) in enumerate(points):
        c[i, np.searchsorted(j, t)] = w
    return j, c


class Chain:
    """Support functions for 0 <= d log H/d log(1+z) <= 2 with r(anchor)=1."""

    def __init__(self, j, anchor):
        self.j = j
        k = np.searchsorted(j, round(anchor * POS))
        if j[k] != round(anchor * POS) or not np.all(np.diff(j) > 0):
            raise ValueError("anchor")
        self.k = k
        q = ((j[:-1] + POS) / (j[1:] + POS)) ** 2
        self.left = (1 / q[:k]).tolist()
        self.right = q[k:].tolist()

    def maximize(self, c):
        x = c.tolist()
        k = self.k
        r = np.ones(len(x))
        for i, l in enumerate(self.left):
            if x[i] > 0:
                x[i] *= l
                r[i] = l
            x[i + 1] += x[i]
        for i, l in zip(range(len(x) - 1, k, -1), reversed(self.right), strict=True):
            if x[i] < 0:
                x[i] *= l
                r[i] = l
            x[i - 1] += x[i]
        r[:k] = np.cumprod(r[k - 1 :: -1])[::-1] if k else []
        r[k + 1 :] = np.cumprod(r[k + 1 :])
        return x[k], r

    def ratio(self, m, sign):
        # Dinkelbach iteration. Positive denominator on a compact set.
        x = 1
        for _ in range(16):
            support, v = self.maximize(sign * (m[1] - x * m[0]))
            p, q = m @ v
            if abs(support) < 1e-13:
                return q / p, v
            x = q / p
        raise ValueError("ratio support")

    def bound(self, m, sign, observed):
        # sign=+1 maximizes the target under the upper ratio inequality.
        # sign=-1 minimizes it under the lower. Check the other side by
        # constructing an equality witness at the returned bound.
        cost = np.zeros(m.shape[1])
        h = np.searchsorted(self.j, round(TARGET[1] * POS))
        if self.j[h] != round(TARGET[1] * POS):
            raise ValueError("high target")
        cost[h] = sign
        g = sign * (observed * m[0] - m[1])

        def side(q):
            b, r = self.maximize(cost + q * g)
            return b, r, g @ r

        a, b = 0.0, 1.0
        x, v, da = side(0.0)
        if da > 1e-12:
            raise ValueError("inactive ratio")
        for _ in range(60):
            _, u, db = side(b)
            if db >= 0:
                break
            b *= 2
        else:
            raise ValueError("infeasible ratio")
        for _ in range(55):
            q = (a + b) / 2
            z, t, d = side(q)
            if d > 0:
                b, _, u, db = q, z, t, d
            else:
                a, x, v, da = q, z, t, d
        if not da <= 0 <= db:
            raise ValueError("dual derivative")
        r = v if db == da else (db * v - da * u) / (db - da)
        if abs(g @ r) > 1.0e-10 or abs(r[h] - sign * x) > 1.0e-10:
            raise ValueError("dual gap")
        return r[h], a, r


def runs(j, r):
    change = np.diff(np.log(r)) / np.diff(np.log(j + POS))
    out = []
    for mask in (abs(change) < 1e-7, abs(change + 2) < 1e-7):
        out.append(int(np.sum(mask)))
    return [*out, len(j) - 1 - sum(out)]


def radial_floor(a, kernels):
    u, h = floor_data(a.out)
    L = Link("floor", "boss2", "lrg1", 0.51, 0.51, product(u, h, 0), 0, 0)
    summary = []
    for mode in WEIGHTS:
        for tag in ("center", "path"):
            j, m = matrix(kernels, L, mode, tag)
            chain = Chain(j, 0.51)
            low, v = chain.ratio(m, -1)
            high, w = chain.ratio(m, 1)
            # |d ln(r/r_fid)/d ln(1+z)| <= 2 on each cell.
            d = padding(L)
            if not L.observed < low / d <= high * d:
                raise ValueError("floor order")
            summary.append(
                [
                    mode,
                    tag,
                    L.observed,
                    low,
                    high,
                    low / d,
                    high * d,
                    width(u, h, 1.0),
                    width(u, h, low),
                    width(u, h, high),
                    width(u, h, low / d),
                    width(u, h, high * d),
                    *runs(j, v),
                    *runs(j, w),
                ]
            )
    write(
        a.out / "galaxy_floor.csv",
        "mode kernel measured min max padded_min padded_max point_width narrowest widest padded_narrowest padded_widest low_flat low_steep low_mixed high_flat high_steep high_mixed",
        summary,
    )


def padding(obs):
    f = lambda k: (1 + 1 / (POS * (1 + cells(k)[0]))) ** 2
    return f(obs.left) * f(obs.right)


def run(a):
    kernels = response(a.out)
    radial_floor(a, kernels)
    rows = []
    for obs in links(a):
        adj = padding(obs)
        for mode in WEIGHTS:
            for tag in ("center", "path"):
                j, m = matrix(kernels, obs, mode, tag)
                chain = Chain(j, TARGET[0])
                for kind, lo, hi in [
                    ("central", obs.observed, obs.observed),
                    ("gaussian", obs.lo, obs.hi),
                    ("central_outer", obs.observed / adj, obs.observed * adj),
                    ("gaussian_outer", obs.lo / adj, obs.hi * adj),
                ]:
                    l, q, v = chain.bound(m, -1, lo)
                    u, w, t = chain.bound(m, 1, hi)
                    if l > u or l < (0.68**2 - 1.0e-9) or u > 1 + 1.0e-9:
                        raise ValueError("bound order")
                    rows.append(
                        [
                            obs.name,
                            mode,
                            tag,
                            kind,
                            lo,
                            hi,
                            l,
                            u,
                            format(q, ".17g"),
                            format(w, ".17g"),
                            *runs(j, v),
                            *runs(j, t),
                        ]
                    )
        print(obs.name, flush=True)
    write(
        a.out / "galaxy_bounds.csv",
        "link mode kernel regime observed_lo observed_hi target_lo target_hi lower_lambda upper_lambda low_flat low_steep low_mixed high_flat high_steep high_mixed",
        rows,
    )


if __name__ == "__main__":
    run(options())
