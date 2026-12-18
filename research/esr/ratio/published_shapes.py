"""What do the surviving one-shape ESR equations actually predict after refitting?"""

from functools import lru_cache

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from cluster_fit import baseline, convention, table
from cluster_strict import COUNT, profiles
from cross_survey import WHOLE, intersect, limits, terms
from family import blocks
from forest_ratio import Z, cases
from joint import Bench, ratio
from joint_audit import Contrast
from releases import MODELS, TARGET, options, write
from ruler_profile import Geometry
from sn_calibration import catalogs

NAMES = ("lcdm", "exponential", "indexpower")


def logF(k, z, p):
    t = np.log1p(z)
    if k == "lcdm":
        return np.log1p(p * np.expm1(3 * t))
    if k == "exponential":
        return p * z
    if k == "indexpower":
        return t * np.exp(p * t)
    raise ValueError(k)


def aspect(k, p, z=Z):
    top = logF(k, z, p)
    return quad(
        lambda y: np.exp((top - logF(k, y, p)) / 2), 0, z, epsrel=5e-13, epsabs=5e-13
    )[0]


def value(k, p, zz=TARGET):
    y, x = logF(k, np.array(zz), p)
    return np.exp((y - x) / 2)


def inverse(k, f):
    lo, hi, _ = MODELS[k].box()
    return brentq(lambda p: aspect(k, p) - f, lo[1], hi[1], xtol=5e-15)


def kinetic(k, p, x):
    if k == "lcdm":
        return p
    slope = p * x if k == "exponential" else x**p * (1 + p * np.log(x))
    return np.exp(logF(k, x - 1, p)) * slope / (3 * x**3)


def caps(k, p):
    if k == "lcdm":
        return p + (1 - p) / 3.5**3, 3.5, p, 1.0
    if k == "exponential":
        x1, x2 = np.clip([3 / p, 2 / p], 1.0, 3.5)
    else:

        def d(x):
            return x**p * (1 + p * np.log(x))

        def j(x):
            return d(x) + p * (1 + 1 / (1 + p * np.log(x)))

        def solve(f):
            return (
                1.0
                if f(1.0) >= 3
                else 3.5
                if f(3.5) <= 3
                else brentq(lambda x: f(x) - 3, 1.0, 3.5)
            )

        if p >= 1.0:
            raise ValueError("check derivative sign")
        x1, x2 = solve(d), solve(j)
    return np.exp(logF(k, x1 - 1, p)) / x1**3, x1, kinetic(k, p, x2), x2


def angular(args):
    rows = []
    for g in cases(args):
        for scale in (3.0, 4.2):
            l, h = g.bounds(scale)
            ceiling = value("lcdm", inverse("lcdm", l))
            for k in NAMES:
                xl, xh, _ = MODELS[k].box()
                lo = inverse(k, l)
                hi = inverse(k, h) if h < aspect(k, xh[1]) else xh[1]
                if aspect(k, xl[1]) > l:
                    raise ValueError("intersect lower end")
                a, b = value(k, hi), value(k, lo)
                test = kinetic(k, hi, 2.0)
                rows.append(
                    [
                        g.name,
                        scale,
                        k,
                        l,
                        h,
                        lo,
                        hi,
                        a,
                        b,
                        ceiling,
                        a - ceiling,
                        test,
                        *caps(k, hi),
                    ]
                )
    write(
        args.out / "published_angles.csv",
        "data width model F_min F_max shape_min shape_max R_min R_max control_max gap Jcap_z1 rho_cap x_rho Jcap x_J",
        rows,
    )


class Allowed:
    def __init__(self, b):
        self.out = b.args.out
        g = self.g = Geometry(b)
        self.old = [k for k, _, _, _ in g.tests] + ["sixdf", "mgs", "elg", "lya"]
        self.profiles = list(profiles(b.args.out))
        pivot = convention(b.args)[2][2]
        self.z = np.array([q.z for q in self.profiles])
        self.fid = np.array(baseline(self.z)) * pivot
        lim = {
            r["data"]: float(r["limit"])
            for r in table(b.args.out / "family.csv")
            if r["model"] == "lcdm"
        }
        self.rad = [("radial_" + k, d, lim[k]) for k, d in blocks(b)]
        self.phot = [Contrast(d) for d in catalogs(b.args)]
        counts = [p.tag for p in self.profiles]
        all51 = self.old + counts
        all57 = all51 + [t[0] for t in self.rad] + ["yfive", "dovekie"]
        self.panels = {
            "BAO": [
                "low",
                "sdss",
                "dr1",
                "official",
                "unified",
                "narrow",
                "sixdf",
                "mgs",
                "elg",
                "lya",
            ],
            "earlier": self.old,
            "with_peaks": all51,
            "all": all57,
            "without_older_forest": [k for k in all57 if k != "lya"],
            "without_unified": [
                k
                for k in all57
                if k
                not in (
                    "unified",
                    "narrow",
                    "expanded",
                    "chain",
                    "narrow_split",
                    "radial_narrow",
                    "radial_expanded",
                    "radial_chain",
                )
            ],
        }

    def intervals(self, m, p):
        t = np.array([70.0, p])
        info = self.g.allowed(m, t)[3]
        if not any(
            all(info[k] for k in names if k in info) for names in self.panels.values()
        ):
            return {name: [] for names in self.panels.values() for name in names}
        for key, d, cut in self.rad:
            info[key] = limits(*terms(key, d, *m.evaluate(d.z, t)), cut)[2]
        for key, d in zip(("yfive", "dovekie"), self.phot, strict=True):
            info[key] = WHOLE if abs(d.check(m, t)[1]) <= 4.2 else []
        xy = np.array(m.evaluate(self.z, t)) / self.fid
        for q, u, v in zip(self.profiles, *xy, strict=True):
            info[q.tag] = q.allowed(u, v, COUNT)
        return info


def scan(est, k):
    m = MODELS[k]

    @lru_cache(maxsize=4096)
    def checks(p):
        details = est.intervals(m, p)
        parts = {}
        for key, names in est.panels.items():
            live = WHOLE
            for name in names:
                live = intersect(live, details[name])
                if not live:
                    break
            if live:
                a, b = max(live, key=lambda s: s[1] - s[0])
                active = [
                    name
                    for name in names
                    if any(
                        abs(l - a) < 1e-7 or abs(h - b) < 1e-7 for l, h in details[name]
                    )
                ]
                parts[key] = (a, b, "|".join(active))
        return parts

    # Resolve connected components numerically. Include every affirmative
    # fit as an extra probe. A finite grid alone cannot rule out tiny islands.
    lo, hi, _ = m.box()
    seeds = [
        float(r["p1"]) for r in table(est.out / "menu_refit.csv") if r["model"] == k
    ]
    g = np.unique(np.r_[np.linspace(lo[1], hi[1], 401), seeds])
    flags = [checks(p) for p in g]

    def inside(a, b, name):
        # a feasible, b infeasible
        for _ in range(31):
            mid = (a + b) / 2
            if name in checks(mid):
                a = mid
            else:
                b = mid
        return a

    for name, items in est.panels.items():
        good = np.array([name in r for r in flags])
        changes = np.flatnonzero(np.diff(np.r_[False, good, False]))
        for j, (i, l) in enumerate(changes.reshape(-1, 2)):
            a = inside(g[i], g[i - 1], name) if i else g[0]
            b = inside(g[l - 1], g[l], name) if l < len(g) else g[-1]

            def edge(point, sign, name=name, items=items):
                low, high, which = checks(point)[name]
                if high - low > 1e-6:
                    nearby = point + sign * 1e-7
                    vals = est.g.allowed(m, np.array([70.0, nearby]))[3]
                    closed = [key for key in items if key in vals and not vals[key]]
                    if not closed:
                        raise ValueError("identify the shape boundary")
                    which = "|".join(closed)
                return low, high, which

            left, right = edge(a, -1), edge(b, 1)
            yield [
                name,
                len(items),
                k,
                j,
                a,
                b,
                value(k, b),
                value(k, a),
                *left,
                *right,
                *caps(k, b),
            ]


def run(b):
    angular(b.args)
    est = Allowed(b)
    rows = []
    for k in NAMES:
        rows.extend(scan(est, k))
        print(k, rows[-3], flush=True)
    write(
        b.args.out / "published_regions.csv",
        "panel count model component lower upper R_min R_max low_A_min low_A_max low_active high_A_min high_A_max high_active rho_cap x_rho Jcap x_J",
        rows,
    )
    reported = []
    for r in table(b.args.out / "menu_refit.csv"):
        k = r["model"]
        if k not in NAMES:
            continue
        p = float(r["p1"])
        R = ratio(MODELS[k], np.array([70.0, p]))
        if abs(R - value(k, p)) > 1e-12 or abs(float(r["R"]) - R) > 1e-9:
            raise ValueError("ratio")
        reported.append(
            [
                r["sample"],
                k,
                p,
                r["h"],
                r["amplitude"],
                r["Q"],
                r["shift"],
                R,
                value(k, p, (0.706, 1.49)),
                aspect(k, p),
                *caps(k, p),
            ]
        )
    write(
        b.args.out / "published_fit.csv",
        "sample model shape h amplitude Q shift R R_near F rho_cap x_rho Jcap x_J",
        reported,
    )


if __name__ == "__main__":
    run(Bench(options()))
