"""Profiles with a knot at each distinct measured redshift. No interpolation of SN residuals."""

import numpy as np
from scipy.optimize import minimize

from joint import MAIN, MODELS, Bench, load_results, ratio, trials
from joint_shape import History
from releases import options, write

# isort: split
from fitting import MAG


class Full(History):
    def __init__(self, b, sample, case="expanded"):
        self.photo = b.photo(sample)
        sn = self.photo.sn
        if sn.cal.any() or np.any(sn.z <= 0):
            raise ValueError("layout requires unanchored candles")
        super().__init__(b.study.cc, b.blocks[case], extra_z=sn.z.round(13))
        self.loc = np.searchsorted(self.z, sn.z.round(13))
        if max(abs(self.z[self.loc] - sn.z)) > 1e-13:
            raise ValueError("unmatched candle z")
        w = self.width
        self.scale = np.r_[np.sqrt(w), np.sqrt(w) * w]
        self.box = [
            (a * v, c * v) for (a, c), v in zip(self.bounds, self.scale, strict=True)
        ]

    def candles(self, I):
        v = self.photo
        integral = I[self.loc]
        pred = MAG * np.log(integral / v.sn.z)
        d = v.wy - v.sn.W @ pred
        coeff = v.proj @ d
        residual = v.WX @ coeff - d
        return residual, coeff, integral

    def extra_cost(self, I, dI):
        residual, _, integral = self.candles(I)
        grad = (residual @ self.photo.sn.W) * (2 * MAG / integral)
        np.add.at(dI, self.loc, grad)
        return residual @ residual

    def lbfgs(self, t, lag=0.0, target=0.0, penalty=0.0, tol=1e-12, steps=5000):
        def objective(x):
            v = x / self.scale
            chi, g = self.state(v)
            e = self.logdiff @ v - target
            return chi + e * (lag + 0.5 * penalty * e), (
                g + (lag + penalty * e) * self.logdiff
            ) / self.scale

        sol = minimize(
            objective,
            t * self.scale,
            method="L-BFGS-B",
            jac=True,
            bounds=self.box,
            options={
                "ftol": tol,
                "gtol": 1e-6,
                "maxiter": steps,
                "maxcor": 24,
                "maxls": 60,
            },
        )
        r = self.state(sol.x / self.scale, True)
        return r, sol

    def relax(self, t, lag=0.0, target=0.0, penalty=0.0):
        r, sol = self.lbfgs(t, lag, target, penalty, tol=3e-13)
        if not sol.success:
            r, sol = self.lbfgs(r.t, lag, target, penalty, tol=1e-12)
        if not sol.success:
            raise ValueError(sol.message)
        return r

    def impose(self, best, x):
        target = np.log(x)
        r = best
        lag = 0.0
        for penalty in (2.0e4, 2.0e4, 1.0e5, 5.0e5, 1.0e6):
            r = self.relax(r.t, lag, target, penalty)
            diff = r.t @ self.logdiff - target
            lag += penalty * diff
            if abs(diff) < 2.0e-7:
                break
        if abs(diff) > 2.0e-5:
            raise ValueError(("log ratio", diff))
        # Restore the linear log constraint exactly by mixing with a limiting slope.
        t = r.t.copy()
        bound = 2.0 if diff > 0 else 0.0
        change = t[self.i : self.j]
        change += (bound - change) * (
            -diff / (self.logdiff[self.i : self.j] @ (bound - change))
        )
        result = self.state(t, True)
        if abs(result.R - x) > 1.0e-11 or abs(result.cost - r.cost) > 0.01:
            raise ValueError("equality restoration")
        return result

    def edge(self, best, sign, limit):
        low = 0.0
        high = 200.0
        r = best
        for _ in range(14):
            if low == 0.0 and high == 200.0:
                trial = 135.0
            else:
                trial = (low + high) / 2
            new = self.relax(r.t, lag=sign * trial)
            delta = new.cost - best.cost
            if delta < limit:
                low = trial
                r = new
                if delta > limit - 0.004:
                    break
            else:
                high = trial
        if r.cost - best.cost < limit - 0.012 or (best.R - r.R) * sign <= 0:
            raise ValueError(("endpoint", sign, r.cost - best.cost))
        return r

    def audit(self, r):
        slopes, mix = r.t[: self.n], r.t[self.n :]
        if (
            np.min(r.t) < -1e-12
            or max(slopes) > 2 + 1e-12
            or max(mix) > 1 + 1e-12
            or np.min(r.u) <= 0
            or np.min(np.diff(r.I)) <= 0
            or abs(r.u[self.j] / r.u[self.i] - r.R) > 1e-10
        ):
            raise ValueError("inadmissible shape")
        # Integrate the two extremal paths by splitting at the switch points.
        a, b = r.u[:-1], r.u[1:]
        x, y = 1 + self.z[:-1], 1 + self.z[1:]
        s = x * np.sqrt(a / b)
        v = y * np.sqrt(b / a)
        lo = a * x * (1 - x / s) + b * (y - s)
        hi = a * (v - x) + b * y * (y / v - 1)
        if np.max(abs(np.diff(r.I) - lo - mix * (hi - lo))) > 1.0e-12:
            raise ValueError("path construction")
        res, coeff, _ = self.candles(r.I)
        if abs(res @ res + r.cc + r.geo - r.cost) > 1e-8:
            raise ValueError("likelihood")
        return coeff


def run(b):
    from scipy.stats import chi2

    rows = []
    paths = []
    keys = ["lcdm", "p1_148", "b4_05_12345"]
    for sample in (*MAIN, "pp", "hoyt", "union15", "union17", "union18"):
        panel = b.panel(sample, "expanded")
        fits = (
            load_results(b.args.out, sample, "expanded", panel)
            if sample in MAIN
            else {k: trials(panel, MODELS[k])[0] for k in keys}
        )
        p = Full(b, sample)
        small = p.n < 100
        if small:
            best, spread = p.fit()
        else:
            results = [p.relax(p.initial(x)) for x in (0.6, 1.0, 1.6)]
            best = min(results, key=lambda r: r.cost)
            spread = max(r.cost for r in results) - best.cost
        if spread > 0.02:
            raise ValueError(("check basins", sample, spread))
        print(sample, "start spread", spread, flush=True)

        def record(tag, r, p=p, sample=sample, best=best, spread=spread):
            beta = p.audit(r)
            if r.cost < best.cost - 0.01:
                raise ValueError("improved minimum")
            rows.append(
                [
                    sample,
                    tag,
                    p.n,
                    r.cost,
                    r.cost - best.cost,
                    r.R,
                    r.cost - r.cc - r.geo,
                    r.cc,
                    r.geo,
                    r.H0,
                    r.amp,
                    beta[0],
                    beta[1] if len(beta) > 1 else "",
                    spread,
                ]
            )
            print(
                sample,
                tag,
                "R",
                round(r.R, 6),
                "delta",
                round(r.cost - best.cost, 6),
                flush=True,
            )
            for i in range(p.n):
                paths.append(
                    [
                        sample,
                        tag,
                        p.z[i],
                        p.z[i + 1],
                        format(r.t[i], ".17g"),
                        format(r.t[i + p.n], ".17g"),
                    ]
                )

        record("minimum", best)
        for k in keys:
            f = fits[k]
            target = ratio(f.model, f.theta)
            record(
                k, p.optimize(best.t, fixed=target) if small else p.impose(best, target)
            )
        for sign, label in [(1, "low"), (-1, "high")]:
            budget = chi2.ppf(0.95, 1)
            record(
                label,
                p.optimize(best.t, sign=sign, cap=best.cost + budget)
                if small
                else p.edge(best, sign, budget),
            )
    write(
        b.args.out / "full_shape.csv",
        "sample target cells chi2 excess R sn cc geometry H0 amp intercept step start_spread",
        rows,
    )
    write(b.args.out / "full_paths.csv", "sample target z0 z1 mean_slope mix", paths)


if __name__ == "__main__":
    run(Bench(options()))
