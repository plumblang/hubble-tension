"""A separate continuation to 2.81 of the successful 57-test witnesses."""

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD, fit
from continuation import extension, radial, validate
from high_forest import Z, variants
from high_separation import Extended
from joint import MAIN, Bench, ratio
from menu_refit import AllLimits, seeds
from menu_verify import points
from predictions import FOREST_CUT
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from histories import ZMAX

SUPPORT = ("U", "V", "AP", "joint")


class Extension:
    def __init__(self, base, data):
        self.base = base
        self.pool = base.pool
        self.data = data
        self.precision = np.linalg.inv(data.c)
        self.sd = np.sqrt(data.c.diagonal())

    def use(self, m):
        self.high = extension(m)
        self.count = len(self.high(m.box()[2])[0]) - 2
        self.labels = [
            *self.base.labels,
            *SUPPORT,
            *["positive" + str(i) for i in range(self.count)],
        ]

    def extra(self, x):
        v, J = self.high(x[:-1])
        a = x[-1]
        contrib = a * v[:2]
        e = contrib - self.data.y
        d = np.c_[a * J[:2], v[:2]]
        # Compare along the direction orthogonal to the predicted ray.
        w = np.array([-v[1], v[0]])
        dw = np.vstack([-J[1], J[0]])
        h = w @ self.data.y
        k = w @ self.data.c @ w
        q = h * h / k
        dq = 2 * h / k * ((self.data.y - h / k * self.data.c @ w) @ dw)
        q2 = e @ self.precision @ e
        g = np.r_[1 - (e / self.sd) ** 2 / 9, 1 - q / 9, 1 - q2 / FOREST_CUT, v[2:]]
        jac = np.vstack(
            [
                (-2 * e / (9 * self.sd**2))[:, None] * d,
                np.r_[-dq / 9, 0.0],
                -2 * e @ self.precision @ d / FOREST_CUT,
                np.c_[J[2:], np.zeros(self.count)],
            ]
        )
        return g, jac

    def scores(self, x, fn):
        l, J = self.base.scores(x, fn)
        v, A = self.extra(x)
        return np.r_[l, v], np.vstack([J, A])

    def confirm(self, m, x, slack):
        self.base.confirm(m, x, slack[: -self.count - 4])
        y, _ = self.high(x[:-1])
        validate(m, x[:-1], y)
        if min(y) <= 0:
            raise ValueError("invalid extension")
        d = x[-1] * y[:2] - self.data.y
        f = y[1] / y[0]
        score = np.r_[
            (d / self.sd) ** 2 / 9,
            self.data.pull(f) ** 2 / 9,
            d @ np.linalg.solve(self.data.c, d) / FOREST_CUT,
        ]
        if max(abs(1 - score - slack[-4 - self.count : -self.count])) > 1.0e-9:
            raise ValueError("independent scores")

    def state(self, m, x):
        v, _ = self.high(x[:-1])
        controls = min(v[2:])
        gap = validate(m, x[:-1], v)
        y = x[-1] * v[:2]
        lo = m.evaluate([1.49], x[:-1])[0][0]
        zlo = m.evaluate([2.13], x[:-1])[0][0]
        if controls <= 0:
            grid = radial(m, x[:-1], np.linspace(ZMAX, Z, 501))
            bad = np.flatnonzero(grid <= 0)
            code = "nonpositive" if len(bad) else "positivity_open"
            return [code, controls, gap, *y, *([""] * 7)]
        e = y - self.data.y
        g = self.extra(x)[0]
        failed = "|".join(k for k, s in zip(SUPPORT, g[:4], strict=True) if s < 0)
        return [
            failed or "within",
            controls,
            gap,
            *y,
            y[1] / y[0],
            v[0] / lo,
            v[0] / zlo,
            *(e / self.sd),
            self.data.pull(v[1] / v[0]),
            e @ self.precision @ e,
        ]


def recover(box, cone, m):
    # A feasible point in a necessary relaxation can be much closer to
    # the late-time data than any unconstrained training optimum.
    fn = box.pool.at(m)
    l, u, _ = m.box()
    faces = cone.faces(m)
    if cone.proposal(m, faces, primal=True)[-1] > 1.0e-7:
        return []
    starts = []

    def loss(y):
        g, J = box.scores(y[:-1], fn)
        return g - y[-1], np.c_[J, -np.ones(len(J))]

    for group in ["angular", "candle", "volume", "forest", "peak"]:
        n = max(i for i, x in enumerate(faces) if x[0] == group) + 1
        v = cone.proposal(m, faces[:n], primal=True)
        if v[0] <= 0:
            continue
        x = np.r_[70.0, v[1:-1] / v[0], v[0]]
        starts.append(("cone_" + group, x))
        slack = loss(np.r_[x, 0])[0]
        candidate = minimize(
            lambda y: -y[-1],
            np.r_[x, min(slack)],
            jac=lambda y: np.r_[np.zeros(len(y) - 1), -1],
            bounds=list(
                zip(np.r_[l, 1.0e-5, -1.0e5], np.r_[u, 1.0e5, 2.0], strict=True)
            ),
            constraints={
                "type": "ineq",
                "fun": lambda y: loss(y)[0],
                "jac": lambda y: loss(y)[1],
            },
            method="SLSQP",
            options={"maxiter": 250, "ftol": 1.0e-11},
        )
        g, _ = box.scores(candidate.x[:-1], fn)
        if min(g) > GUARD:
            starts.append(("interior", candidate.x[:-1]))
            break
    if len(starts) < 2:
        return []
    return starts


def run(b):
    a = b.args
    dist = list(variants(a))
    base = AllLimits(b)
    primary = Extension(base, dist[0])
    cone = Extended(b, dist[0])
    fallback = {}
    prior = {(s, k): np.r_[t, A] for _, s, k, t, A in points(a.out)}
    rows, choices = [], []
    head = "result min_control gap U V F R149 R213 radial transverse AP joint"
    for s in MAIN:
        panel = b.panel(s, NONE)
        start = dict(seeds(a.out, s))
        for (label, k), x in prior.items():
            if label != s:
                continue
            m = MODELS[k]
            primary.use(m)
            before = primary.state(m, x)
            q = panel.result(m, x[:-1])
            # A passing point is already a witness. Avoid optimizing against
            # the extrapolation when testing the original fixed prediction.
            if before[0] == "within":
                g = primary.scores(x, base.pool.at(m))[0]
                primary.confirm(m, x, g)
                result = q, x[-1], g, "original"
            else:
                result = fit(panel, primary, m, [("original", x), *start[k]])
            if result is None and k.startswith("b"):
                if k not in fallback:
                    fallback[k] = recover(primary, cone, m)
                if fallback[k]:
                    result = fit(panel, primary, m, fallback[k])
            row = [s, k, q.chi, q.score, *before]
            if result is None:
                rows.append([*row, "open", "open", *([""] * 31)])
                print(s, k, before[0], "open", flush=True)
                continue
            f, A, slack, seed = result
            y = np.r_[f.theta, A]
            after = primary.state(m, y)
            if after[0] != "within" or min(slack) < -1.0e-8:
                raise ValueError(k)
            tight = "|".join(
                primary.labels[j] for j in np.flatnonzero(slack < 2 * GUARD)
            )
            rows.append(
                [
                    *row,
                    seed,
                    *after,
                    f.chi,
                    f.score,
                    f.chi - q.chi,
                    f.offset,
                    ratio(m, f.theta),
                    tight,
                    format(A, ".17g"),
                    *[format(u, ".17g") for u in f.theta],
                    *([""] * (13 - len(f.theta))),
                ]
            )
            if seed != "original":
                print(s, k, before[0], seed, round(f.chi - q.chi, 4), flush=True)
            for j in dist:
                e = y[-1] * primary.high(f.theta)[0][:2] - j.y
                d = e / np.sqrt(j.c.diagonal())
                ap = j.pull(after[5])
                dev = e @ np.linalg.solve(j.c, e)
                choices.append(
                    [
                        s,
                        k,
                        j.label,
                        *d,
                        ap,
                        dev,
                        int(max(*abs(d), abs(ap)) <= 3 and dev <= FOREST_CUT),
                    ]
                )
    write(
        a.out / "high_fit.csv",
        "sample model original_chi original_Q "
        + " ".join("fixed_" + v for v in head.split())
        + " seed "
        + head
        + " chi Q change shift R tight amplitude h "
        + " ".join("p" + str(i) for i in range(1, 13)),
        rows,
    )
    write(
        a.out / "high_alternatives.csv",
        "sample model extraction radial transverse AP joint within",
        choices,
    )


if __name__ == "__main__":
    run(Bench(options()))
