"""Profile R in the entire slope-bounded class with clocks and an uncalibrated ruler.

The cell variables parametrize attainable histories exactly. The optimizer is
numerical, so the endpoints reported here are feasible histories, not outer bounds.
"""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from envelopes import areas, solve
from geometry import calc
from joint import MAIN, Bench, load_results, ratio
from releases import AP, DH, DM, DV, TARGET, options, prior, write


@dataclass
class Result:
    cost: float
    R: float
    H0: float
    amp: float
    cc: float
    geo: float
    u: np.ndarray
    I: np.ndarray
    t: np.ndarray


def nuisance(block, x):
    a, b = block.W @ x, block.W @ block.y
    amp = (a @ b) / (a @ a)
    residual = amp * a - b
    if amp <= 0:
        raise ValueError("invalid scale")
    return residual @ residual, amp, 2 * amp * (residual @ block.W)


class History:
    def __init__(self, cc=None, geometry=None, slopes=(0.0, 2.0), extra_z=()):
        self.cc, self.g = cc, geometry
        self.z = np.unique(
            np.concatenate(
                [np.r_[0.0, TARGET, extra_z]]
                + [b.z for b in [cc, geometry] if b is not None]
            )
        )
        self.i, self.j = np.searchsorted(self.z, TARGET)
        self.n = len(self.z) - 1
        self.width = np.diff(np.log1p(self.z))
        self.flat = geometry is not None and (geometry.role != DH).any()
        if self.flat and slopes != (0.0, 2.0):
            raise ValueError("area formula requires 0 to 2")
        self.bounds = [slopes] * self.n + ([(0.0, 1.0)] * self.n if self.flat else [])
        self.logdiff = np.zeros(len(self.bounds))
        self.logdiff[self.i : self.j] = -self.width[self.i : self.j]

    def geometry_cost(self, x):
        return nuisance(self.g, x)

    def extra_cost(self, I, dI):
        return 0.0

    def state(self, t, details=False):
        u = np.exp(-np.r_[0.0, np.cumsum(t[: self.n] * self.width)])
        du = np.zeros(len(u))
        I = np.zeros(len(u))
        cc = h = geo = amp = extra = 0.0
        grad = np.zeros_like(t)
        if self.cc is not None:
            idx = np.searchsorted(self.z, self.cc.z)
            H = 1 / u[idx]
            cc, h, d = nuisance(self.cc, H)
            np.add.at(du, idx, -d * H**2)
        if self.g is not None:
            block = self.g
            idx = np.searchsorted(self.z, block.z)
            if self.flat:
                f = t[self.n :]
                lo, hi = areas(self.z, u)
                I[1:] = np.cumsum(lo + f * (hi - lo))
            val = calc(block, u[idx], I[idx]) if self.flat else u[idx]
            geo, amp, d = self.geometry_cost(val)
            g_u = (block.role == DH) + (block.role == DV) / 3 - (block.role == AP)
            g_m = (block.role == DM) + 2 * (block.role == DV) / 3 + (block.role == AP)
            np.add.at(du, idx, d * g_u * val / u[idx])
            if self.flat:
                dI = np.zeros_like(I)
                np.add.at(dI, idx, d * g_m * val / I[idx])
                extra = self.extra_cost(I, dI)
                dd = np.cumsum(dI[:0:-1])[::-1]
                x, y = 1 + self.z[:-1], 1 + self.z[1:]
                root = np.sqrt(u[:-1] * u[1:]) * (f * y - (1 - f) * x)
                du[:-1] += dd * ((1 - 2 * f) * x + root / u[:-1])
                du[1:] += dd * ((1 - 2 * f) * y + root / u[1:])
                grad[self.n :] = dd * (hi - lo)
        grad[: self.n] = -self.width * np.cumsum((du * u)[:0:-1])[::-1]
        if details:
            return Result(
                cc + geo + extra, np.exp(t @ self.logdiff), h, amp, cc, geo, u, I, t
            )
        return cc + geo + extra, grad

    def initial(self, s):
        return np.r_[np.full(self.n, s), np.full(self.n if self.flat else 0, 0.5)]

    def optimize(self, t, *, fixed=None, sign=None, cap=None):
        if sign is not None:

            def objective(p):
                return 20 * sign * (self.logdiff @ p), 20 * sign * self.logdiff

            rules = [
                {
                    "type": "ineq",
                    "fun": lambda p: cap - self.state(p)[0],
                    "jac": lambda p: -self.state(p)[1],
                }
            ]
        else:

            def objective(p):
                c, g = self.state(p)
                return c / 10, g / 10

            rules = (
                []
                if fixed is None
                else [
                    {
                        "type": "eq",
                        "fun": lambda p: self.logdiff @ p - np.log(fixed),
                        "jac": lambda p: self.logdiff,
                    }
                ]
            )
        for ftol in [1e-11, 1e-10, 1e-9]:
            sol = minimize(
                objective,
                t,
                method="SLSQP",
                jac=True,
                bounds=self.bounds,
                constraints=rules,
                options={"ftol": ftol, "maxiter": 1400},
            )
            t = sol.x
            if sol.success:
                break
        r = self.state(t, True)
        if (
            not sol.success
            or (fixed is not None and abs(r.R - fixed) > 1e-7)
            or (cap is not None and r.cost > cap + 1e-6)
        ):
            raise ValueError((sol.message, cap, sign, r))
        return r

    def fit(self):
        fits = [self.optimize(self.initial(s)) for s in (0.4, 1.0, 1.6)]
        return min(fits, key=lambda r: r.cost), max(r.cost for r in fits) - min(
            r.cost for r in fits
        )

    def endpoints(self, r, budget):
        return [self.optimize(r.t, sign=sgn, cap=r.cost + budget) for sgn in (1, -1)]


def run(b):
    args = b.args
    cc = b.study.cc
    g = b.blocks["expanded"]
    full = g.subset(g.role != DV)
    rad = g.subset(g.role == DH)
    official = b.blocks["official"]
    reduced = cc.subset(~np.isin(cc.z, [0.6797, 1.363]))
    if len(reduced.z) != 13:
        raise ValueError("pair cut")
    experiments = {
        "clocks": History(cc),
        "clocks_drop_nearest": History(reduced),
        "radial": History(None, rad),
        "radial_clocks": History(cc, rad),
        "flat": History(None, full),
        "flat_clocks": History(cc, full),
        "all_geometry": History(None, g),
        "all_geometry_clocks": History(cc, g),
        "official_clocks": History(cc, official),
        "narrow_clocks": History(cc, b.blocks["narrow"]),
        "drop_pair": History(cc, b.blocks["absent_pair"]),
    }
    for k, w in [("tight", (0.0, 1.5)), ("loose", (0.0, 3.0)), ("turn", (-1.0, 3.0))]:
        experiments["radial_" + k] = History(cc, rad, w)
        experiments["clock_" + k] = History(cc, None, w)
    old = prior("des_step")
    values = [
        ("original_" + k, old[k].ratio()) for k in ["lcdm", "p1_148", "b4_05_12345"]
    ]
    for s in MAIN:
        fits = load_results(args.out, s, "expanded", b.panel(s, "expanded"))
        values.extend(
            (s + "_" + k, ratio(fits[k].model, fits[k].theta))
            for k in ["lcdm", "p1_148", "b4_05_12345"]
        )
    rows, paths, fixed, details = [], [], [], []
    for k, p in experiments.items():

        def record(tag, line, k=k, p=p):
            details.append(
                [
                    k,
                    tag,
                    line.R,
                    line.cost,
                    line.cc,
                    line.geo,
                    line.H0 if p.cc else "",
                    line.amp if p.g else "",
                ]
            )
            for j, z in enumerate(p.z):
                paths.append(
                    [
                        k,
                        tag,
                        z,
                        line.u[j],
                        line.I[j] if p.flat else "",
                        line.t[j] if j < p.n else "",
                        line.t[j + p.n] if p.flat and j < p.n else "",
                    ]
                )

        best, spread = p.fit()
        record("minimum", best)
        if k in ("flat", "radial"):
            conic = solve(p.g)
            if abs(conic.chi - best.cost) > 2e-5:
                raise ValueError(("conic minimum", k))
        for label, budget in [
            ("plus1", 1.0),
            ("plus3.84", chi2.ppf(0.95, 1)),
            ("plus9", 9.0),
        ]:
            ends = p.endpoints(best, budget)
            if k in ("flat", "radial"):
                for sign, e in zip((1, -1), ends, strict=True):
                    check = solve(p.g, budget=budget + conic.chi, sign=sign)
                    if abs(check.ratio - e.R) > 5e-6:
                        raise ValueError(("conic endpoints", k, sign, e.R, check.ratio))
            for direction, end in zip(("lo", "hi"), ends, strict=True):
                record(label + "_" + direction, end)
            if ends[0].R > best.R + 1e-7 or ends[1].R < best.R - 1e-7:
                raise ValueError("minimum outside profile")
            rows.append(
                [
                    k,
                    *p.bounds[0],
                    label,
                    best.cost,
                    best.R,
                    spread,
                    ends[0].R,
                    ends[1].R,
                ]
            )
        print(
            k,
            round(best.cost, 4),
            *[np.round(row[-2:], 4) for row in rows[-3:]],
            flush=True,
        )
        for tag, target in values:
            r = p.optimize(best.t, fixed=target)
            if r.cost < best.cost - 1e-5:
                raise ValueError(("profile improved minimum", k, r.cost, best.cost))
            fixed.append([k, tag, target, r.cost, r.cost - best.cost])
            record(tag, r)
    write(
        args.out / "shape.csv",
        "data s_min s_max budget chi2 representative_R start_spread low high",
        rows,
    )
    write(args.out / "shape_fixed.csv", "data target R chi2 excess", fixed)
    write(args.out / "shape_detail.csv", "data fit R chi2 cc geo H0 amp", details)
    write(
        args.out / "shape_paths.csv",
        "data fit z r integral slope_to_next mixing_fraction",
        paths,
    )


if __name__ == "__main__":
    run(Bench(options()))
