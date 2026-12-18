"""What the eBOSS radial contrast can say without a cross-tracer covariance."""

import numpy as np
from scipy.optimize import minimize

from dr16 import Z, extractions
from monotone import atoms, Form
from neighbours import near
from transfer import fitted
from observations import options, write
from radial import endpoints, evaluate
from search import Study


def correlation(y, c, ratio):
    a, b = np.sqrt(np.diag(c))
    d = abs(y[0] - y[1] * ratio)
    u = ratio * b
    # Cauchy extremes, including singular limits. The pull increases with rho.
    lower, upper = d / (a + u), d / abs(a - u)
    critical = (a * a + u * u - (d / 3) ** 2) / (2 * a * u)
    return lower, upper, critical


def match(panel, r, z, target):
    # Fixing H(z1)/H(z2) is linear in the coefficients of a fixed root.
    m = r.model
    power, indices = (m.root, m.support) if isinstance(m, Form) else (2, (0,))
    mat = atoms(np.array(z))[:, indices]
    weights = mat[0] - target**power * mat[1]
    rhs = target**power - 1
    lo, hi, _ = m.box()
    scale = np.ones(len(r.theta))
    scale[0] = 70
    sensitivity = np.r_[0.0, weights]
    loss = panel.predictor(m)

    def objective(t):
        residual, jacobian = loss(t * scale)
        return residual @ residual - r.chi, 2 * (residual @ jacobian) * scale

    seed = np.zeros_like(r.theta)
    seed[0] = r.theta[0]
    seed[1] = rhs / weights[0]
    if not np.all((lo <= seed) & (seed <= hi)):
        raise ValueError(("no feasible start", r.model))
    solutions = []
    for guess in (seed, r.theta):
        solution = minimize(
            objective,
            guess / scale,
            jac=True,
            method="SLSQP",
            bounds=list(zip(lo / scale, hi / scale, strict=True)),
            constraints={
                "type": "eq",
                "fun": lambda t: sensitivity @ t - rhs,
                "jac": lambda t: sensitivity,
            },
            options={"ftol": 1e-10, "maxiter": 600},
        )
        q = panel.result(m, solution.x * scale)
        inv = m.evaluate(z, q.theta)[0]
        if solution.success and q.ok and abs(inv[1] / inv[0] - target) < 1e-8:
            solutions.append(q)
    if not solutions:
        raise ValueError((m, solution.message))
    result = min(solutions, key=lambda fit: fit.chi)
    if (
        abs(panel.sn.direct(m, result.theta)[0] - result.sn) > 1e-5
        or result.chi < r.chi - 1e-5
    ):
        raise ValueError(("fit mismatch", m))
    return result


def costs(extraction, r):
    y, c = extraction.radial()
    inv, dm = r.model.evaluate(Z, r.theta)
    ratio = inv[1] / inv[0]
    t = inv[::-1]
    d = np.linalg.solve(c, t)
    norm = (d @ y) / (d @ t)
    residual = norm * t - y
    pull = evaluate(y, c, ratio)
    if norm <= 0 or abs(pull**2 - residual @ np.linalg.solve(c, residual)) > 1e-8:
        raise ValueError("projection")
    g = np.column_stack([dm, inv]).ravel()
    amp, full = extraction.profile(g)
    if full < pull**2 - 1e-7:
        raise ValueError("marginalization")
    return [ratio, pull, *correlation(y, c, ratio), norm, pull**2, amp, full]


def run(study):
    out = study.args.out
    sources = list(extractions(study.lib, study.args.cache))
    labels = ["lcdm", *near(out)]
    rows = []
    checks = []
    for name in ("des_late", "des_late_step"):
        p, fits = fitted(study, name)
        for extraction in sources:
            y, c = extraction.radial()
            for k, r in fits.items():
                detail = costs(extraction, r)
                rows.append([name, extraction.name, k, r.chi, r.offset, *detail])
            for k in labels:
                r = fits[k]
                ratio = costs(extraction, r)[0]
                for budget in (0, 1, 9):
                    target = (
                        y[0] / y[1]
                        if budget == 0
                        else np.clip(ratio, *endpoints(y, c, budget))
                    )
                    witness = r if target == ratio else match(p, r, Z, target)
                    test = costs(extraction, witness)
                    if abs(test[0] - target) > 1e-8 or test[6] > budget + 1e-6:
                        raise ValueError("radial witness")
                    checks.append(
                        [
                            name,
                            extraction.name,
                            k,
                            budget,
                            target,
                            test[6],
                            test[8],
                            witness.chi - r.chi,
                            witness.offset,
                            *[format(v, ".17g") for v in witness.theta],
                            *([""] * (4 - len(witness.theta))),
                        ]
                    )
    write(
        out / "eboss.csv",
        "training extraction model training_chi2 step ratio pull_zero min_abs_pull max_abs_pull rho_three radial_scale radial_chi2 joint_scale joint_chi2",
        rows,
    )
    write(
        out / "eboss_refits.csv",
        "training extraction model budget target radial_chi2 joint_chi2 cost step h p1 p2 p3",
        checks,
    )


if __name__ == "__main__":
    run(Study(options()))
