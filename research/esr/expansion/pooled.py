"""Confront a common time-redshift curve with both mass strata in the DESI clock."""

import csv
import numpy as np
from scipy.optimize import nnls
from scipy.stats import chi2

from histories import T, W, inv
from monotone import panel_for, loaded, Form, atoms
from observations import K, options, write
from search import Study, PANELS
from stacks import prediction
from validation import results
from wang import EARLY, LATE, aggregate, recover

GROUP = np.eye(2).repeat(4, axis=0)
DIFF = np.eye(8)[EARLY] - np.eye(8)[LATE]


def weights(out, s):
    yield "published", np.diag(s**2)
    with (out / "wang_cov.csv").open() as f:
        cache = list(csv.DictReader(f))
    for key in ("within", "reselect"):
        cov = np.array(
            [
                [float(r["age" + str(i)]) for i in range(8)]
                for r in cache
                if r["method"] == key
            ]
        )
        yield key, np.diag(np.diag(cov)) if key == "within" else cov


def matrices(cov):
    W = np.linalg.inv(np.linalg.cholesky(cov))
    A = W @ GROUP
    return W - A @ np.linalg.pinv(A) @ W, np.linalg.inv(
        np.linalg.cholesky(DIFF @ cov @ DIFF.T)
    )


def cone(z, t, cov, monotone):
    # Positive H gives decreasing cosmic time. If H is increasing, time
    # as a function of log(1+z) is also convex. Interval slopes suffice.
    u = np.log1p(z)
    ends = np.sort(u)[1:]
    X = (
        np.maximum(ends[None, :] - u[:, None], 0)
        if monotone
        else (u[:, None] < ends[None, :]).astype(float)
    )
    P, _ = matrices(cov)
    b, error = nnls(P @ X, P @ t)
    residual = t - X @ b
    W = np.linalg.inv(np.linalg.cholesky(cov))
    offsets = np.linalg.lstsq(W @ GROUP, W @ residual, rcond=None)[0]
    theta = X @ b + GROUP @ offsets
    gradients = X.T @ P.T @ P @ (theta - t)
    if min(gradients) < -1e-8 or max(abs(gradients * b)) > 1e-7:
        raise ValueError("cone dual")
    return error**2, offsets, theta


def necessary(z):
    # Compare pairs 24. The excess cannot exceed the time between their
    # starts, itself bounded by a fraction of high-mass interval 12.
    if not z[4] < z[1] < z[5] < z[3] < z[7]:
        raise ValueError("redshift ordering changed")
    f = np.log((1 + z[5]) / (1 + z[1])) / np.log((1 + z[5]) / (1 + z[4]))
    return f, DIFF[1] - DIFF[3] - f * (np.eye(8)[4] - np.eye(8)[5])


def histories(study, name):
    yield from results(study.args.out, name, study.panel(PANELS[name]))
    yield from loaded(study.args.out, panel_for(study, name), name)


class Ages:
    def __init__(self, galaxies):
        self.g = galaxies
        self.groups = galaxies.groups()
        idx = np.arange(48)
        a = (2 * idx + 1) * np.pi / 96
        x = np.cos(a)
        z = 0.1 * (1 + x)
        self.z = z
        diff = galaxies.z[:, None] * 10 - 1 - x
        V = (-1.0) ** idx * np.sin(a) / np.where(diff == 0, 1, diff)
        V[(diff == 0).any(axis=1)] = (diff == 0)[(diff == 0).any(axis=1)]
        self.V = V / V.sum(axis=1, keepdims=True)
        self.v = z[:, None] * T
        self.features = atoms(self.v)
        self.trials = np.linspace(0.030, 0.2, 13)

    def evaluate(self, r):
        m = r.model
        if isinstance(m, Form):
            val = (1 + self.features[:, :, m.support] @ r.theta[1:]) ** (-1 / m.root)
        elif m.n:
            val = m.evaluate(self.v.ravel(), r.theta)[0].reshape(self.v.shape)
        else:
            val = inv(m.name, 1 + self.v, r.theta)
        t = -self.z * K / r.theta[0] * ((val / (1 + self.v)) @ W)
        time = self.V @ t
        check = np.searchsorted(self.g.z[np.argsort(self.g.z)], self.trials)
        pick = np.argsort(self.g.z)[np.minimum(check, len(time) - 1)]
        error = max(abs(time[pick] - prediction(r, self.g.z[pick])))
        if error > 1e-7:
            raise ValueError((m.label, error))
        return time, error


def main():
    args = options()
    study = Study(args)
    g, vec = recover(args)
    z, t, s = g.summarize(g.groups()).T
    f, d = necessary(z)
    models = list(weights(args.out, s))
    bounds = []
    for key, cov in models:
        for monotone in (False, True):
            v, off, fit = cone(z, t, cov, monotone)
            # A known true age shape with only two offsets fit gives an
            # upper reference via chi-square(6) for known Gaussian covariance.
            bounds.append(
                [
                    key,
                    int(monotone),
                    v,
                    chi2.sf(v, 6),
                    f,
                    d @ t,
                    np.sqrt(d @ cov @ d),
                    *(off.tolist()),
                    *fit,
                ]
            )
            print(key, monotone, v, f, d @ t, np.sqrt(d @ cov @ d), flush=True)
    write(
        args.out / "wang_cone.csv",
        "noise monotone minimum_chi2 chi6_tail start_fraction violation_Gyr sigma G1 G2 "
        + " ".join(f"fitted{i}" for i in range(8)),
        bounds,
    )
    matrices_cache = [matrices(cov) for key, cov in models]
    details = []
    dist = aggregate(np.column_stack([z, t, s]))[0]
    ages = Ages(g)
    for name in ("des", "des_step"):
        for r in histories(study, name):
            pred = prediction(r, z)
            time, err = ages.evaluate(r)
            empirical = np.array([np.median(g.age[b] - time[b]) for b in ages.groups])
            dt = DIFF @ pred
            rates = K * (z[LATE] - z[EARLY]) / ((1 + dist[:, 0]) * dt)
            headline = r.theta[0] / r.model.evaluate([0.12], r.theta)[0][0]
            row = [
                name,
                r.model.label,
                headline,
                dist[:, -1] @ rates,
                *dt,
                d @ pred,
                err,
            ]
            for P, Q in matrices_cache:
                row.extend(
                    [
                        np.linalg.norm(P @ (t - pred)) ** 2,
                        np.linalg.norm(Q @ DIFF @ (t - pred)) ** 2,
                        np.linalg.norm(P @ empirical) ** 2,
                    ]
                )
            details.append(row)
        print(name, flush=True)
    write(
        args.out / "wang_predictions.csv",
        "panel model H012 pooled_rate low13 low24 high13 high24 inequality interpolation_error "
        + " ".join(
            f"{key}_{name}"
            for key, _ in models
            for name in ("eight", "four", "individual")
        ),
        details,
    )


if __name__ == "__main__":
    main()
