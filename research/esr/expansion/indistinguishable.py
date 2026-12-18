"""Witnesses for observational near-equivalence on the entire redshift interval."""

from fractions import Fraction as F
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog, minimize_scalar

from convex import floor
from histories import Model
from fitting import MAG
from physics import bernstein
from observations import options, write
from render import literal, powers
from search import Study, PANELS
from validation import results


def mimic(omega, n):
    u = np.linspace(0, 1, 4097)
    a = 1 - 5 * u / 7
    weighted = bernstein(u, n) * np.sqrt(omega * a + (1 - omega) * a**4)[:, None]
    # Minimize error only on a mesh. The certificate is on the continuum.
    mat = np.vstack([weighted, -weighted])
    opt = linprog(
        np.r_[np.zeros(n), 1.0],
        A_ub=np.column_stack([mat[:, 1:], -np.ones(len(mat))]),
        b_ub=np.repeat([1.0, -1.0], len(a)) - mat[:, 0],
        bounds=[(0.02, 50.0)] * n + [(0, None)],
        method="highs",
        options={
            "primal_feasibility_tolerance": 1e-10,
            "dual_feasibility_tolerance": 1e-10,
        },
    )
    if not opt.success:
        raise ValueError(opt.message)
    return np.r_[1.0, np.round(opt.x[:n], 13)], opt.fun


def enclosing_target(omega, q):
    # Locate interior maxima before rounding outwards. The certificate below
    # is independent of the guessed locations and the minimizer's accuracy.
    def residual(u):
        a = 1 - 5 * np.atleast_1d(u) / 7
        return abs(
            (bernstein(u, len(q) - 1) @ q) * np.sqrt(omega * a + (1 - omega) * a**4) - 1
        )

    u = np.linspace(0, 1, 4097)
    e = residual(u)
    idx = np.flatnonzero((e[1:-1] >= e[2:]) & (e[1:-1] >= e[:-2])) + 1
    high = max(e)
    for i in idx:
        s = minimize_scalar(
            lambda x: -residual(x)[0],
            bounds=(u[i - 1], u[i + 1]),
            method="bounded",
            options={"xatol": 1e-13},
        )
        high = max(high, -s.fun)
    return np.ceil(high * 1e8) / 1e8


def certify(omega, q, bound):
    # q is a polynomial in u. For p=1, a=1/(1+z)=1-5u/7.
    # (r/r_LCDM)^2 = q(u)^2 [Omega*a + (1-Omega)*a^4].
    U = Polynomial([F(0), F(1)])
    a = 1 - F(5, 7) * U
    om = F(literal(omega))
    Q = Polynomial(powers(q))
    P = Q**2 * (om * a + (1 - om) * a**4)
    delta = F(literal(bound))
    # The derivative sign of H is the sign of 2q-(7/5-u) q'.
    deriv = Polynomial([i * c for i, c in enumerate(Q.coef) if i])
    D = 2 * Q - (F(7, 5) - U) * deriv
    certs = [
        floor(f, F(0), F(1)) for f in (P - (1 - delta) ** 2, (1 + delta) ** 2 - P, D)
    ]
    return [v for pair in certs for v in pair]


def main():
    args = options()
    study = Study(args)
    rows = []
    for name in ("des", "des_step", "pp", "pp_ceph"):
        p = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(args.out, name, p)}
        ref = fits["lcdm"]
        h, om = ref.theta
        for n in (5, 12):
            m = Model("bernstein", 1, n, tuple(range(1, n + 1)))
            q, err = mimic(om, n)
            bound = enclosing_target(om, q)
            certificate = certify(om, q, bound)
            t = np.r_[h, q[1:]]
            fit = p.result(m, t)
            best = fits[m.label]
            if not fit.physical[0] or abs(fit.sn - p.sn.direct(m, t)[0]) > 1e-6:
                raise ValueError("shape")
            v = p.predictor(ref.model)(ref.theta, True)[0]
            w = p.predictor(m)(t, True)[0]
            diff = sum(np.linalg.norm(a - b) ** 2 for a, b in zip(v, w, strict=True))
            # Above residuals are after profiling. Calculate the fixed-nuisance
            # change separately in the catalogue coordinates.
            sn = p.sn.sn
            flow = ~sn.cal

            d = np.zeros(len(flow))

            def dist(r):
                return r.model.evaluate(sn.z[flow], r.theta)[1]

            d[flow] = MAG * np.log(dist(fit) / dist(ref))

            def rates(r):
                return r.theta[0] / r.model.evaluate(p.cc.z, r.theta)[0]

            def geometry(r):
                v, w = r.model.evaluate(p.bao.z, r.theta)
                return p.bao.prediction(v, w, v[:, None], w[:, None])[0] * ref.amp[0]

            frozen = sum(
                np.linalg.norm(s) ** 2
                for s in (
                    sn.W @ d,
                    p.cc.W @ (rates(fit) - rates(ref)),
                    p.bao.block.W @ (geometry(fit) - geometry(ref)),
                )
            )

            rows.append(
                [
                    name,
                    m.label,
                    format(h, ".17g"),
                    format(om, ".17g"),
                    err,
                    bound,
                    *certificate,
                    fit.chi - best.chi,
                    fit.chi - ref.chi,
                    diff,
                    frozen,
                    m.elapsed(t) - ref.model.elapsed(ref.theta),
                    *[format(a, ".17g") for a in q[1:]],
                    *([""] * (12 - n)),
                ]
            )
            print(name, n, bound, fit.chi - best.chi, diff, frozen, flush=True)
    write(
        args.out / "imitation.csv",
        "panel model H0 omega mesh_error certified_error lower_margin lower_depth upper_margin upper_depth slope_margin slope_depth above_best above_lcdm profiled_norm2 same_nuisance_norm2 delta_dt_Gyr "
        + " ".join("q" + str(i) for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    main()
