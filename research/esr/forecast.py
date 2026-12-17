"""Exploratory ranges for a future radial clock, before looking at any such data."""

import csv
from scipy.optimize import minimize, root
import numpy as np

from inputs import write
from stress import gl, elapsed, BOX
from reproduce import arguments, Sample, rate

WINDOW = gl(16, np.log([2.8, 3.2]))


def predict(model, p):
    return np.array([rate(model, 3.0, p), elapsed(model, p, *WINDOW)])


def profile(sample, model, p, offset):
    direction = sample.white @ sample.survey

    def residual(q):
        r = sample.residual("SN", model, np.exp(q))
        if offset:
            r = r - direction * (direction @ r) / (direction @ direction)
        return r

    def score(q):
        r = residual(q)
        return r @ r

    start = np.log(p)
    budget = score(start) + 9.0
    center = predict(model, p)
    # Scale log parameters by their local changes in whitened residuals.
    steps = np.eye(len(start)) * 1e-5
    scale = np.array(
        [
            6e-5 / np.linalg.norm(residual(start + h) - residual(start - h))
            for h in steps
        ]
    )

    def coordinates(u):
        return start + scale * u

    def derivative(fun, u):
        return np.array(
            [fun(u + step * 1e-20j).imag / 1e-20 for step in np.eye(len(u))]
        )

    def margin(u):
        return (budget - score(coordinates(u))) / 9

    def normal(u):
        # The profiled residual is orthogonal to the survey direction.
        dual = sample.white.T @ residual(coordinates(u))
        return (
            -2
            / 9
            * derivative(lambda v: dual @ sample.mu(model, np.exp(coordinates(v))), u)
        )

    bounds = []
    for i in range(2):
        limits = []
        for sign in [1, -1]:

            def objective(u):
                return sign * predict(model, np.exp(coordinates(u)))[i] / center[i]

            fit = minimize(
                objective,
                np.zeros_like(start),
                method="SLSQP",
                jac=lambda u: derivative(objective, u),
                bounds=(np.log(BOX[model]) - start[:, None]) / scale[:, None],
                constraints={
                    "type": "ineq",
                    "fun": margin,
                    "jac": normal,
                },
                options={"ftol": 1e-10, "maxiter": 300},
            )

            # Refine the constrained proposal to a stationary boundary point.
            def equations(v):
                u = v[:-1]
                return np.r_[derivative(objective, u) - v[-1] * normal(u), margin(u)]

            proposal = fit.x
            g = normal(proposal)
            multiplier = derivative(objective, proposal) @ g / (g @ g)
            solved = root(equations, np.r_[proposal, multiplier], tol=1e-10)
            q = coordinates(solved.x[:-1])
            lo, hi = np.log(BOX[model]).T
            if (
                not solved.success
                or solved.x[-1] <= 0
                or np.any((q <= lo) | (q >= hi))
                or np.max(abs(solved.fun)) > 1e-8
                or abs(score(q) - budget) > 1e-7
            ):
                raise ValueError((model, fit, solved))
            limits.append(predict(model, np.exp(q))[i])
        if not limits[0] < center[i] < limits[1]:
            raise ValueError((model, limits))
        bounds.extend([limits[0], center[i], limits[1]])
    return bounds


def forecast(s, out):
    rows = []
    with (out / "screens.csv").open() as f:
        for r in csv.DictReader(f):
            name = r["model"]
            if name not in (
                "lcdm",
                "stretch",
                "powerlaw",
                "fluid",
                "exponential",
                "indexpower",
            ):
                continue
            p = [float(r[k]) for k in ("a", "b", "d") if r[k]]
            rows.append(
                [r["nuisance"], name, *profile(s, name, p, r["nuisance"] == "loss2")]
            )
    write(out / "forecast.csv", "nuisance model H2_lo H2 H2_hi dt_lo dt dt_hi", rows)


if __name__ == "__main__":
    args = arguments()
    forecast(Sample(args.cache), args.out)
