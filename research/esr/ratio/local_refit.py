"""Can the sharp bend be removed at the same ruler, candle and clock cuts?"""

import numpy as np

from accommodate import GUARD, fit
from high_fit import Extension
from high_forest import Z, variants
from joint import MAIN, Bench, ratio
from menu_refit import AllLimits
from menu_summary import snapshot
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from histories import coordinate
from physics import bernstein, partition, rates
from shape import derivative_matrix

BENT = "b5_12_123456789abc"
FAMILIES = (BENT, "b5_10_123456789a", "b4_05_12345")
LAWS = {"rising": 0.0, "dust025": 0.25, "dust030": 0.30}
PIECES = 32


def controls(m, dust, pieces=PIECES):
    # On each cell use a Bernstein upper bound for q^3 by Jensen and
    # the chord upper bound for x^(1-2p), both positive. Retain the
    # original coordinate scale when extending past the last knot.
    n = m.n
    if m.p not in (1, 2) or len(m.support) != n or not 0 <= dust < 1:
        raise ValueError("law unsupported")
    limit, length = coordinate(Z, m.p)
    t = np.zeros((n + 1, n + 1))
    for j in range(n + 1):
        t[j, : j + 1] = bernstein(limit, j)
    matrix = partition(n, pieces) @ t
    u = np.linspace(0, limit, pieces + 1)
    g = (1 - m.p * length * u) ** (2 - 1 / m.p)
    left = np.eye(n + 2, n + 1) * (1 - np.arange(n + 2) / (n + 1))[:, None]
    right = np.eye(n + 2, n + 1, -1) * (np.arange(n + 2) / (n + 1))[:, None]
    d = (left + right) @ matrix @ derivative_matrix(m.p, n)
    c = 1.5 * dust * (g[:-1, None, None] * left + g[1:, None, None] * right)

    def evaluate(x):
        q = m.coefficients(x[:-1])
        y = matrix @ q
        gap = d @ q - (c @ (y**3)[..., None])[..., 0]
        jac = d - (c * (3 * y * y)[:, None, :]) @ matrix
        return np.r_[y.ravel(), gap.ravel()], np.pad(
            np.vstack([matrix.reshape(-1, n + 1), jac.reshape(-1, n + 1)])[:, 1:],
            ((0, 0), (1, 1)),
        )

    return evaluate


class Restricted(Extension):
    def restrict(self, m, dust):
        self.use(m)
        self.size = len(self.labels)
        self.dust = dust
        self.allowed = controls(m, dust)
        self.labels.extend(
            ["control"] * ((m.n + 1) * PIECES) + ["kinetic"] * ((m.n + 2) * PIECES)
        )

    def scores(self, x, fn):
        g, j = super().scores(x, fn)
        v, L = self.allowed(x)
        return np.r_[g, v], np.vstack([j, L])

    def confirm(self, m, x, slack):
        super().confirm(m, x, slack[: self.size])
        v = rates(m, x[:-1], np.linspace(0, Z, 5001))
        if min(v[:, 1]) <= self.dust or min(v[:, 0]) <= self.dust:
            raise ValueError("negative density or kinetic term")


def run(b):
    a = b.args
    box = Restricted(AllLimits(b), next(variants(a)))
    rows = []
    for s in MAIN:
        p = b.panel(s, NONE)
        fit0 = {
            k: np.r_[t, A]
            for case, l, k, t, A in snapshot(a)
            if l == s and case == "continued"
        }
        base = p.result(MODELS["lcdm"], fit0["lcdm"][:-1])
        for k in FAMILIES:
            m = MODELS[k]
            x = fit0[k]
            original = p.result(m, x[:-1])
            result = None
            for tag, d in LAWS.items():
                box.restrict(m, d)
                starts = [
                    ("previous", x),
                    ("smooth", np.r_[m.box()[2], fit0["lcdm"][-1]]),
                ]
                if result is not None:
                    starts.append(("weaker", np.r_[result[0].theta, result[1]]))
                result = fit(p, box, m, starts)
                print(
                    s, k, tag, "open" if result is None else result[0].chi, flush=True
                )
                if result is None:
                    rows.append([s, k, tag, d, "open", *([""] * 29)])
                    continue
                f, A, g, seed = result
                t = f.theta
                z = np.linspace(0, Z, 5001)
                u, v = rates(m, t, z).T
                tight = "|".join(
                    dict.fromkeys(box.labels[j] for j in np.flatnonzero(g < 2 * GUARD))
                )
                rows.append(
                    [
                        s,
                        k,
                        tag,
                        d,
                        seed,
                        f.chi,
                        f.chi - original.chi,
                        f.chi - base.chi,
                        f.score - base.score,
                        f.sn,
                        f.clocks,
                        f.offset,
                        ratio(m, t),
                        1.5 * v[0],
                        min(u),
                        min(v),
                        z[np.argmin(v)],
                        min(g[: box.size]),
                        min(g[box.size :]),
                        tight,
                        format(A, ".17g"),
                        *[format(q, ".17g") for q in t],
                        *([""] * (13 - len(t))),
                    ]
                )
    write(
        a.out / "local_refit.csv",
        "sample model law dust result chi cost vs_lcdm delta_Q sn clocks step R slope0 min_density min_cap z_cap test_margin law_margin tight amplitude h "
        + " ".join("p" + str(j) for j in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
