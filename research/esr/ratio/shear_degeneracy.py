"""An exact distance ambiguity for shear ratios, followed by attacks with other data."""

import numpy as np
from scipy.integrate import quad

from accommodate import fit
from high_fit import SUPPORT, Extension
from high_forest import Z, variants
from joint import MAIN, Bench, check, ratio
from local_summary import candidates
from menu_refit import AllLimits
from predictions import FOREST_CUT
from releases import MODELS, TARGET, options, write
from reserve import NONE
from shear_data import load
from shear_geometry import coeff, efficiency, ratios, sample
from shear_inputs import VECTORS
from shear_score import Contrast

# isort: split
from histories import T, W

LCDM = MODELS["lcdm"]
QUINTIC = "b4_05_12345"


class Orbit:
    """I_b=I/(1+b I), with the old H0 and a dust plus Lambda seed."""

    n = 0
    label = "projective"
    name = label

    @staticmethod
    def box():
        return (
            np.array([40.0, 0.01, -0.25]),
            np.array([110.0, 0.95, 0.25]),
            np.array([70.0, 0.3, 0.0]),
        )

    @staticmethod
    def evaluate(z, theta):
        z = np.atleast_1d(z).astype(float)
        if not np.all((z >= 0) & (z <= Z)):
            raise ValueError("outside projective extension")
        _, w, b = theta
        r = 1 / np.sqrt(1 + w * ((1 + z) ** 3 - 1))
        u = z * ((1 + w * ((1 + z[:, None] * T) ** 3 - 1)) ** (-0.5) @ W)
        v = 1 + b * u
        if not np.min(v.real) > 0:
            raise ValueError("distance pole")
        return r / v**2, u / v

    @staticmethod
    def code():
        return 0.0


def beta(om, R):
    r, I = LCDM.evaluate(TARGET, np.array([70.0, om]))
    q = np.sqrt(R * r[0] / r[1])
    return (q - 1) / (I[0] - q * I[1])


def differential(f, x):
    return np.stack(
        [np.imag(f(x + 1j * 1.0e-18 * e)) / 1.0e-18 for e in np.eye(len(x))], axis=-1
    )


class Last(Extension):
    def use(self, m):
        self.count = 1
        self.labels = [*self.base.labels, *SUPPORT, "denominator"]

        def values(t):
            r, d = m.evaluate([Z], t)
            return np.r_[r, d, 1 / (1 - t[2] * d)]

        self.high = lambda t: (values(t), differential(values, t))

    def confirm(self, m, x, slack):
        self.base.confirm(m, x, slack[:-5])
        _, om, b, a = x
        v, _ = self.high(x[:-1])
        seed = quad(lambda z: 1 / np.sqrt(1 + om * ((1 + z) ** 3 - 1)), 0, Z)[0]
        den = 1 + b * seed
        r = 1 / (np.sqrt(1 + om * ((1 + Z) ** 3 - 1)) * den**2)
        dist = quad(lambda z: m.evaluate([z], x[:-1])[0][0], 0, Z)[0]
        if np.max(abs(v - [r, dist, den])) > 1.0e-9:
            raise ValueError("different high-distance integral")
        e = a * v[:2] - self.data.y
        q = np.r_[
            (e / self.sd) ** 2 / 9,
            self.data.pull(v[1] / v[0]) ** 2 / 9,
            e @ np.linalg.solve(self.data.c, e) / FOREST_CUT,
        ]
        if np.max(abs(1 - q - slack[-5:-1])) > 1.0e-8:
            raise ValueError("different high scores")


def equivalence(surveys, rows, s, m, v):
    # Compare to the seed with the *same* matter fraction. A lens-dependent
    # amplitude is unknown, so compensate before averaging across lens slices.
    b = v[-1]
    for d in surveys:
        src, I, lenses = sample(d, LCDM, v[:2], "central")
        tr = efficiency(d, src, I, lenses)
        x, y, M = sample(d, m, v, "central")
        fixed = efficiency(d, x, y, M)
        shifted = [
            (z, w * (1 + b * u), p)
            for (z, w, u), (_, _, p) in zip(lenses, M, strict=True)
        ]
        adjusted = efficiency(d, x, y, shifted)
        err = np.max(abs(adjusted.kernel - tr.kernel))
        if err > 1.0e-10:
            raise ValueError(("lost lens compensation", s, err))
        panel = Contrast.read(d, "small")
        r, rfix, rmatch = [ratios(coeff(t, d)) for t in (tr, fixed, adjusted)]
        rows.append(
            [
                s,
                d.key,
                *v,
                ratio(LCDM, v[:2]),
                ratio(m, v),
                *r,
                *rfix,
                *rmatch,
                err,
                *[panel.evaluate(w) for w in (r, rfix, rmatch)],
            ]
        )


def enforce(m, kind, omega, target):
    def constraints(x):
        if kind == "reference":
            return np.array([x[2]])
        q = ratio(m, x[:-1]) - target
        if kind == "fixed_shape":
            return np.array([q, x[1] - omega])
        return np.array([q])

    return lambda x: (constraints(x), differential(constraints, x))


def run(a):
    b = Bench(a)
    m = Orbit()
    points = {
        (s, k): np.r_[t, A] for law, s, k, t, A in candidates(a) if law == "continued"
    }
    surveys = [load(a, key) for key in VECTORS]
    limits = Last(AllLimits(b), next(iter(variants(a))))
    limits.use(m)
    model = limits.pool.at(m)
    frozen, models, checklist, transfer = [], [], [], []
    for s in MAIN:
        panel = b.panel(s, NONE)
        h, w, A = points[s, "lcdm"]
        target = ratio(MODELS[QUINTIC], points[s, QUINTIC][:-1])
        new = beta(w, target)
        v = np.array([h, w, new])
        equivalence(surveys, transfer, s, m, v)
        baseline = panel.result(LCDM, np.array([h, w]))

        def record(tag, x, s=s, baseline=baseline, panel=panel, target=target):
            f = panel.result(m, x[:-1])
            check(panel, f)
            slack = limits.scores(x, model)[0][:-1]
            failures = [
                k for k, j in zip(limits.labels[:-1], slack, strict=True) if j < 0
            ]
            for k, j in zip(limits.labels[:-1], slack, strict=True):
                checklist.append([s, tag, k, j])
            if not failures:
                limits.confirm(m, x, limits.scores(x, model)[0])
            models.append(
                [
                    s,
                    tag,
                    *x,
                    target,
                    ratio(m, x[:-1]),
                    f.sn,
                    f.clocks,
                    f.offset,
                    f.chi - baseline.chi,
                    min(slack),
                    len(failures),
                    "|".join(failures),
                ]
            )

        record("seed", np.array([h, w, 0.0, A]))
        record("shifted", np.r_[v, A])
        starts = [("seed", np.array([h, w, 0.0, A])), ("shifted", np.r_[v, A])]
        for u in (0.12, 0.21, 0.27, 0.36, 0.45, 0.65):
            c = beta(u, target)
            if abs(c) < 0.25:
                starts.append((str(u), np.array([h, u, c, A])))
        for tag in ("reference", "free", "fixed_shape", "match_ratio"):
            result = fit(
                panel,
                limits,
                m,
                starts,
                equality=None if tag == "free" else enforce(m, tag, w, target),
            )
            if result is None:
                frozen.append([s, tag, "no_witness", ""])
            else:
                f, a0, _, name = result
                frozen.append([s, tag, "within", name])
                record(tag, np.r_[f.theta, a0])
        print(s, "R", ratio(LCDM, [h, w]), target, "shift", new, flush=True)
    write(
        a.out / "projective.csv",
        "sample case h omega b scale target R sn clocks step delta_chi min_slack failed blocks",
        models,
    )
    write(a.out / "projective_search.csv", "sample case outcome start", frozen)
    write(a.out / "projective_limits.csv", "sample case block slack", checklist)
    write(
        a.out / "projective_shear.csv",
        "sample selection h omega b R_seed R_shifted seed1 seed2 fixed1 fixed2 same1 same2 max_kernel_error seed_q fixed_q adjusted_q",
        transfer,
    )


if __name__ == "__main__":
    run(options())
