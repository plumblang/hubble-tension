"""Rate-only comparison of the ten nonlinear or fixed-shape reference laws."""

import numpy as np
from scipy.optimize import differential_evolution, minimize

from continuation import radial
from radial_minimax import BANDS, Experiment, linear, summary
from radial_network import inputs, panels
from releases import MODELS, options, write

LINKED = ("stretch", "doubleexp")
MAX_NODES = 50000


def optimize(X, m):
    start = 0 if m.label in LINKED else 1
    lo, hi, initial = m.box()
    if start == len(initial):
        return initial

    def point(u):
        return np.r_[initial[:start], u]

    def fun(u):
        return X.compute(m, point(u))[0]

    def residual(v):
        f = radial(m, point(v[:-1]), X.z)[X.idx]
        h = np.where(X.inv, f, 1 / f)
        a, b = h[X.i], h[X.j]
        return v[-1] - (X.a * b - X.b * a) / (X.c * b + X.d * a)

    bounds = list(zip(lo[start:], hi[start:], strict=True))
    opt = differential_evolution(
        fun, bounds, seed=46587, tol=1.0e-10, popsize=10, maxiter=420, polish=False
    )
    ref = minimize(
        lambda v: v[-1],
        np.r_[opt.x, opt.fun],
        bounds=[*bounds, (0, max(X.y / X.s))],
        constraints={"type": "ineq", "fun": residual},
        method="SLSQP",
        options={"ftol": 1.0e-12},
    )
    return point(min((opt.x, ref.x[:-1], initial[start:]), key=fun))


def allow(a, b, lo, hi):
    # Necessary inequalities y*A+(1-y)*B >= 0 over lo <= y <= hi.
    margin = 1.0e-11 * np.maximum(1.0, abs(a) + abs(b))
    d = a - b
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (-b - margin) / d
    return not np.any((d == 0) & (b < -margin)) and (
        np.max(t[d > 0], initial=lo) <= np.min(t[d < 0], initial=hi)
    )


class Prior:
    def __init__(self, X, m, width):
        self.k = m.label
        L, U, _ = m.box()
        r = np.maximum(X.a - X.c * width, 0) / (X.b + X.d * width)
        ok = r > 0
        direct = ~X.inv[X.i]
        a = np.where(direct, X.i, X.j)[ok]
        b = np.where(direct, X.j, X.i)[ok]
        self.r = r[ok]
        self.z, self.w = X.z[X.idx[a]], X.z[X.idx[b]]
        self.i, self.j = np.log1p(self.z), np.log1p(self.w)
        self.x, self.y = 1 + self.z, 1 + self.w
        self.log = np.log(self.r)
        if self.k in LINKED:
            self.ylo, self.yhi = np.log([L[0], U[0]])
            t = 1
        elif self.k in ("fluid", "cpl"):
            self.ylo, self.yhi = L[1], U[1]
            t = 2
        else:
            t = 1
        self.low, self.high = L[t:], U[t:]

    def possible(self, lo, hi):
        k = self.k
        if k in ("powerlaw", "exponential", "indexpower"):
            if k == "powerlaw":
                d = (self.i - self.j) / 2
            if k == "exponential":
                d = (self.z - self.w) / 2
            if k == "indexpower":
                p = np.where(self.i > self.j, hi[0], lo[0])
                value = (self.i * np.exp(p * self.i) - self.j * np.exp(p * self.j)) / 2
            else:
                value = np.maximum(d * lo[0], d * hi[0])
            return np.all(value >= self.log - 1.0e-11)
        if k in LINKED:
            f, g = (self.i, self.j) if k == "stretch" else (self.z, self.w)
            p = np.where(f > g, hi[0], lo[0])
            d = np.exp(p * f) - np.exp(p * g)
            return allow(d - self.log, -self.log, self.ylo, self.yhi)
        if k == "fluid":
            a = self.i[:, None]
            b = self.j[:, None]
            mix = 1 - self.r**2
        elif k == "cpl":
            a = 3 * np.c_[self.i, self.i - 1 + 1 / self.x]
            b = 3 * np.c_[self.j, self.j - 1 + 1 / self.y]
            lo = lo + [1, 0]
            hi = hi + [1, 0]
            mix = self.x**3 - self.r**2 * self.y**3
        else:
            raise ValueError(k)
        # exp(A)-r^2 exp(B) = exp(B) (exp(A-B)-r^2). Keep the common
        # exponent correlated. A and B have nonnegative feature vectors.
        upper = np.maximum((a - b) * lo, (a - b) * hi).sum(axis=1)
        q = np.exp(upper) - self.r**2
        cap = q * np.exp(np.where(q >= 0, b @ hi, b @ lo))
        cap = np.minimum(cap, np.exp(a @ hi) - self.r**2 * np.exp(b @ lo))
        args = (cap, mix) if k == "fluid" else (mix, cap)
        return allow(*args, self.ylo, self.yhi)

    def reject(self):
        scale = self.high - self.low
        stack = [(self.low, self.high, 0)]
        count = depth = 0
        while stack and count < MAX_NODES:
            lo, hi, d = stack.pop()
            count += 1
            depth = max(d, depth)
            if not self.possible(lo, hi):
                continue
            if d >= 70:
                return False, count, depth
            j = np.argmax((hi - lo) / scale)
            L, U = lo.copy(), hi.copy()
            U[j] = L[j] = (lo[j] + hi[j]) / 2
            stack.extend(((lo, U, d + 1), (L, hi, d + 1)))
        return not stack, count, depth


def run(a):
    X = Experiment(dict(panels(inputs(a.out)[0]))["all"])
    rows, splits = [], []
    for k, m in MODELS.items():
        if linear(m):
            continue
        t = optimize(X, m)
        w = X.compute(m, t)[0]
        low = w
        if len(t) > 1:
            low = ""
            for gap in (1.9e-5, 2.0e-4, 0.002, 0.02, 0.2):
                l = w - gap
                success, count, depth = Prior(X, m, l).reject()
                splits.append([k, l, w, count, depth, int(success)])
                if success:
                    low = l
                    break
        print(k, w, low, flush=True)
        rows.append(summary(X, "all", k, t, low))
    write(a.out / "radial_named.csv", BANDS, rows)
    write(a.out / "radial_prior.csv", "model tested upper boxes depth excluded", splits)


if __name__ == "__main__":
    run(options())
