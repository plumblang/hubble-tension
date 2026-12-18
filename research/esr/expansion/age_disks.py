"""Stress an exact clock with an independent geometric scale. Never sum the budgets."""

import numpy as np
from scipy.optimize import brentq, minimize, minimize_scalar

from age_shape import read
from audits import compare_bins
from disk_refit import cost, CUT
from external import disks, masers
from fitting import MAG
from histories import T, W
from monotone import MixedPool, check
from observations import C, K, options, write
from search import Study
from transfer import fitted

TIME = 0.680
INNER = 1e-5


class Anchored:
    """Eliminate H0 via the clock, leave five independent velocity witnesses."""

    def __init__(self, p, r, sn, hosts):
        self.p = p
        self.r = r
        self.model = r.model
        self.sn = sn
        self.hosts = hosts
        self.v = np.array([v for _, v in hosts])
        self.low, self.high, self.vel, sigma = self.v.T
        self.sigma = np.hypot(sigma, 250)
        self.template = p.predictor(self.model)
        # Residual slices use the whitened data lengths. The panel slices
        # index the interpolation grid, whose SN length is different.
        n, m, _ = map(len, p.data)
        self.tests = (slice(n, n + m), slice(n + m, None))
        self.eval = MixedPool(np.r_[p.sn.z, sn.z]).at(self.model)
        self.ages = MixedPool(1.8 + 0.4 * T).at(self.model)
        self.weights = (0.4 * K / TIME) * W / (2.8 + 0.4 * T)
        self.offset = np.column_stack(
            [np.ones(len(sn.z)), sn.role == "sn.dovekie_legacy_modulus"]
        )[:, : p.sn.k]
        lo, hi, _ = self.model.box()
        self.lo = lo[1:]
        self.hi = hi[1:]
        if self.model.label in ("cubic", "doubleexp") or p.sn.ladder:
            raise ValueError("scale-dependent template")
        J = self.template(r.theta)[1][:, 1:]
        self.unit = 1 / np.maximum(0.2, np.linalg.norm(J, axis=0))
        self.bounds = (
            list(zip(self.lo / self.unit, self.hi / self.unit, strict=True))
            + [(-4, 4)] * 5
        )
        self.cache = None

    def scaled(self, shape):
        t = np.r_[70.0, shape]
        r, _, dr, _ = self.ages(t)
        if max(abs(dr[:, 0])) > 1e-10:
            raise ValueError("H0 enters inverse-rate shape")
        t[0] = self.weights @ r
        return t, np.vstack([self.weights @ dr[:, 1:], np.eye(len(shape))])

    def point(self, shape):
        t, _ = self.scaled(shape)
        p = self.p.result(self.model, t)
        if abs(self.model.elapsed(t) - TIME) > 1e-10 or not p.ok:
            raise ValueError("wrong clock")
        return p

    def bins(self, t):
        s = self.p.sn
        _, area, _, d_area = self.eval(t)
        n = len(s.z)
        _, _, mag = s.transform(t, area[:n], d_area[:n])
        dm = -s.nuis[:, :n] @ (MAG * d_area[:n] / area[:n, None])
        u = self.sn.W @ (
            MAG * np.log((1 + self.sn.z) * area[n:]) + self.offset @ mag - self.sn.y
        )
        J = self.sn.W @ (MAG * d_area[n:] / area[n:, None] + self.offset @ dm)
        return u @ u, 2 * u @ J

    def arrays(self, x):
        if self.cache is not None and np.array_equal(x, self.cache[0]):
            return self.cache[1]
        shape = x[:-5] * self.unit
        t, B = self.scaled(shape)
        B *= self.unit
        flow = x[-5:]
        z = (self.vel + flow * self.sigma) / C
        r, area, _, d_area = MixedPool(z).at(self.model)(t)
        da = C * area / ((1 + z) * t[0])
        d_angular = C * d_area / ((1 + z) * t[0])[:, None]
        d_angular[:, 0] -= da / t[0]
        dz = self.sigma * (r / t[0] - da / C) / (1 + z)
        G = np.column_stack([d_angular @ B, np.diag(dz)])
        f, D = self.template(t)
        J = D @ B
        sn, ds = self.bins(t)
        costs = [f[q] @ f[q] for q in self.tests]
        jac = [2 * f[q] @ J[q] for q in self.tests]
        limits = (
            np.r_[t[0] - 40, 110 - t[0], 27 - sn, 25 - costs[0], 25 - costs[1]] - INNER
        )
        g = np.vstack([B[0], -B[0], -ds @ B, -jac[0], -jac[1]])
        budgets = np.column_stack([g, np.zeros((5, 5))])
        cond = np.r_[
            limits,
            da - self.low - INNER,
            self.high - da - INNER,
            CUT - flow @ flow - INNER,
        ]
        grad = np.vstack([budgets, G, -G, np.r_[np.zeros(len(shape)), -2 * flow]])
        extra = f @ f - self.r.chi
        value = (extra / 10, np.r_[2 * f @ J / 10, np.zeros(5)], cond, grad)
        self.cache = (x.copy(), value)
        return value

    def initial(self, shape):
        t = self.point(shape)
        shifts = np.array([v[-1] for v in masers(t, self.hosts)])
        return np.r_[shape / self.unit, np.clip(shifts, -3, 3)]

    def attempt(self, shape):
        x0 = self.initial(shape)
        fit = minimize(
            lambda x: self.arrays(x)[:2],
            x0,
            method="SLSQP",
            jac=True,
            bounds=self.bounds,
            constraints=[
                dict(
                    type="ineq",
                    fun=lambda x: self.arrays(x)[2],
                    jac=lambda x: self.arrays(x)[3],
                )
            ],
            options=dict(ftol=1e-10, maxiter=180),
        )
        # Re-evaluate every endpoint on the actual uncompressed coordinates.
        val = self.point(np.clip(fit.x[:-5] * self.unit, self.lo, self.hi))
        if not 40 <= val.theta[0] <= 110:
            return None
        score = cost(self.model, val.theta, self.v)
        if (
            score > CUT
            or max(val.clocks - 25, val.bao - 25, compare_bins(self.sn, val) - 27) > 0
        ):
            return None
        return val

    def run(self):
        r = self.r
        fixed = self.point(r.theta[1:])
        baseline = self.arrays(self.initial(r.theta[1:]))[2][:5]
        actual = np.array(
            [
                fixed.theta[0] - 40,
                110 - fixed.theta[0],
                27 - compare_bins(self.sn, fixed),
                25 - fixed.clocks,
                25 - fixed.bao,
            ]
        )
        if max(abs(baseline + INNER - actual)) > 1e-5:
            raise ValueError("constraint axes")
        if cost(self.model, fixed.theta, self.v) <= CUT:
            return "scale", fixed
        best = self.attempt(r.theta[1:])
        if best is not None and best.chi <= r.chi + 9:
            return "refit", best
        start = self.model.box()[2][1:]
        for seed in [0.5 * (r.theta[1:] + start), start]:
            new = self.attempt(seed)
            if new is not None and (best is None or new.chi < best.chi):
                best = new
        if best is None:
            return "unresolved", None
        return ("refit" if best.chi <= r.chi + 9 else "expensive"), best


def interval(a):
    t = a.r.theta.copy()

    def curve(h):
        t[0] = h
        return cost(a.model, t, a.v) - CUT

    sol = minimize_scalar(curve, method="bounded", bounds=(40, 110))
    if not sol.success or sol.fun >= 0:
        raise ValueError("no central disk interval")
    low, high = brentq(curve, 40, sol.x), brentq(curve, sol.x, 110)
    for h in np.linspace(40, 110, 15):
        if (curve(h) <= 0) != (low <= h <= high):
            raise ValueError("multiple intervals")
    scale = a.r.theta[0] * a.model.elapsed(a.r.theta)
    return low, high, scale / high, scale / low


def run(study):
    sn = study.lib.block("dovekie_split")
    hosts = list(disks(study.lib))[:5]
    base = read(study.args.out, "age_native")
    output = []
    examples = []
    for key in ("des", "des_step"):
        p, models = fitted(study, key)
        for row in base:
            if row["panel"] != key:
                continue
            name = row["model"]
            r = models[name]
            a = Anchored(p, r, sn, hosts)
            fixed = a.point(r.theta[1:])
            if abs(float(row["H0"]) - fixed.theta[0]) > 1e-6:
                raise ValueError("wrong reference")
            before, after = [cost(a.model, v.theta, a.v) for v in (r, fixed)]
            status, w = a.run()
            bounds = interval(a)
            record = [key, name, before, after, *bounds, status]
            trials = [("original", r), ("scale", fixed), ("refit", w)]
            if before > CUT:
                t = r.theta.copy()
                t[0] = np.clip(t[0], bounds[0] + 0.001, bounds[1] - 0.001)
                trials.append(("anchor", p.result(r.model, t)))
            if name == "lcdm":
                # Hold matter fixed on the feasible side of the velocity budget.
                trials.append(("contrast", a.point(np.array([0.287]))))
            for stage, z in trials:
                if z is None or (stage == "refit" and status == "scale"):
                    continue
                measure = list(masers(z, hosts))
                price = sum(x[-1] ** 2 for x in measure)
                if abs(price - cost(a.model, z.theta, a.v)) > 1e-5:
                    raise ValueError("inverse-distance mismatch")
                if stage in ("anchor", "contrast"):
                    check(p, z)
                    if price > CUT or z.chi - r.chi > 9:
                        raise ValueError("invalid diagnostic point")
                examples.append(
                    [
                        key,
                        name,
                        stage,
                        z.chi - r.chi,
                        price,
                        z.clocks,
                        compare_bins(sn, z),
                        z.bao,
                        z.offset,
                        z.model.elapsed(z.theta),
                        *[format(float(x), ".17g") for x in z.theta],
                        *([""] * (13 - len(z.theta))),
                    ]
                )
            if w:
                error = check(p, w)
                record.extend(
                    [
                        w.chi - r.chi,
                        cost(a.model, w.theta, a.v),
                        w.theta[0],
                        w.offset,
                        error,
                    ]
                )
            else:
                record.extend([""] * 5)
            output.append(record)
            if len(output) % 50 == 0:
                print(len(output), len(base), flush=True)
    write(
        study.args.out / "age_disks.csv",
        "panel model flow_original flow_scale h_lo h_hi time_lo time_hi status training_cost flow H0 step numerical_error",
        output,
    )
    write(
        study.args.out / "age_disk_points.csv",
        "panel model stage training_cost flow clocks compressed_sn geometry step dt_Gyr h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        examples,
    )


if __name__ == "__main__":
    run(Study(options(), write_overlap=False))
