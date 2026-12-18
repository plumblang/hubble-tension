"""Repair the floor witnesses with conserved matter and one canonical field."""

import numpy as np

from cluster_fit import table
from continuation import Z, coordinate
from gas_refit import LIMIT
from joint import MAIN, Bench
from radial_bounded import subdivide
from radial_evaluate import parameters
from radial_joint import FLOOR_BAND, Constrained
from releases import MODELS, options, write
from resolving_refit import clusters

# isort: split
from physics import bernstein, minimum, rates
from shape import derivative_matrix


def bound(m, t):
    z = np.linspace(0.0, Z, 5621)
    return minimum(m, t, z, rates(m, t, z))


class Field:
    def __init__(self, m, d, seed, pieces=16):
        if not m.n or len(m.support) != m.n:
            raise ValueError("dense family needed")
        self.m, self.d, self.seed = m, d, seed
        n = m.n
        end, L = coordinate(Z, m.p)
        self.M = subdivide(n, end, pieces).reshape(pieces, n + 1, n + 1)
        # E=x^(1+p)/P. Positivity of J is D > (3/2)d g P^3,
        # g=x^(1-2p). Restrict to the three full families at the floor.
        u = np.linspace(0.0, end, pieces + 1)
        if m.p == 0:
            g = np.exp(L * u)
        elif m.p == 0.5:
            g = np.ones_like(u)
        elif m.p == 1:
            g = 1 - L * u
        else:
            raise ValueError("unreviewed convexity")
        v = np.arange(n + 2) / (n + 1)
        left = np.eye(n + 2, n + 1) * (1 - v[:, None])
        right = np.eye(n + 2, n + 1, -1) * v[:, None]
        self.D = (left + right) @ self.M @ derivative_matrix(m.p, n)
        self.C = 1.5 * d * (g[:-1, None, None] * left + g[1:, None, None] * right)

    def __call__(self, t):
        q = self.m.coefficients(t)
        v = self.M @ q
        values = self.D @ q - (self.C @ ((v**3)[:, :, None]))[:, :, 0]
        J = self.D - (self.C * (3 * v * v)[:, None, :]) @ self.M
        J = J.reshape(-1, len(q))
        J[:, 0] = 0.0
        return values.ravel(), J

    def vacuum(self, ref):
        # Interpolate a smooth, slightly higher dust-plus-vacuum shape.
        m = self.m
        U, L = coordinate(Z, m.p)
        u = (1 - np.cos(np.linspace(0, np.pi, m.n + 1))) * U / 2
        x = (1 - m.p * L * u) ** (-1 / m.p) if m.p else np.exp(L * u)
        E = np.sqrt(1 + (self.d + 0.018) * (x**3 - 1))
        q = np.linalg.solve(bernstein(u, m.n), x ** (1 + m.p) / E)
        return np.r_[ref, np.clip(q[1:], 0.02, 50.0)]


def shortlist(a):
    return {
        (r["sample"], r["model"]): r
        for r in table(a.out / "radial_joint.csv")
        if r["slope"] == "1"
        and r["mode"] == "linked"
        and float(r["width"]) < FLOOR_BAND
    }


def run(b):
    a = b.args
    c = Constrained(b)
    fitted = shortlist(a)
    given = [("floor", r) for r in fitted.values()] + [
        (r["side"], r) for r in table(a.out / "radial_extreme.csv")
    ]
    fixed = []
    for law, r in given:
        fixed.append(
            [
                law,
                r["sample"],
                r["model"],
                r["R"],
                r["width"],
                *bound(MODELS[r["model"]], parameters(r)),
            ]
        )
    write(
        a.out / "radial_capacity.csv",
        "law sample model R width density z_density kinetic z_kinetic",
        fixed,
    )
    all_attempts, results, decisions = [], [], []
    for d in (0.25, 0.30):
        for (s, k), r in sorted(fitted.items()):
            m = MODELS[k]
            t, A = parameters(r), float(r["A"])
            h0 = c.f.baselines[s].theta[0]
            _, _, ruler = c.f.data[s, "lcdm"]
            seed = [("tied", t, A)]
            field = Field(m, d, seed)
            field.seed.append(("interpolated", field.vacuum(h0), ruler))
            _, prior, P = c.f.data[s, k]
            field.seed.append(("original", prior, P))
            j = len(c.attempts)
            fit = c.fit("linked", True, s, k, physics=field)
            all_attempts.extend([d, *q] for q in c.attempts[j:])
            if fit is None:
                decisions.append([d, s, k, "open", "", ""])
                print(d, s, k, "open", flush=True)
                continue
            x, v = fit
            mass = bound(m, x[:-1])
            lower = min(field(x[:-1])[0])
            if min(mass[0], mass[2]) <= d or lower <= 0:
                raise ValueError("negative kinetic energy")
            results.append((d, x, v, mass, lower))
            decisions.append(
                [
                    d,
                    s,
                    k,
                    "within" if v[6] <= FLOOR_BAND else "higher_witness",
                    v[6],
                    v[8],
                ]
            )
            print(d, s, k, v[6], v[8], mass[2], flush=True)
    write(
        a.out / "radial_scalar_starts.csv",
        "dust mode slope sample model start status iterations margin slope_margin training flow width active failed accepted kinetic_margin",
        all_attempts,
    )
    write(
        a.out / "radial_scalar_status.csv", "dust sample model state width R", decisions
    )
    refs = [("lcdm", c.f.baselines[s].theta) for s in MAIN]
    data = refs + [(r[3], x[:-1]) for _, x, r, _, _ in results]
    labels, V = clusters(a, data)
    rows, terms = [], []
    for j, (d, x, r, mass, lower) in enumerate(results):
        diff = V[j + len(MAIN)] - V[MAIN.index(r[2])]
        i = np.argmax(diff)
        if diff[i] > LIMIT:
            raise ValueError((r[:4], labels[i], diff[i]))
        terms.append([d, *r[2:4], *diff])
        rows.append(
            [
                d,
                *r[2:],
                diff[i],
                labels[i],
                *mass,
                lower,
                *(format(v, ".17g") for v in [x[-1], *x[:-1]]),
            ]
        )
    write(
        a.out / "radial_scalar.csv",
        "dust sample model start prior width edge R step dSN dCC training dQ flow margin slope_margin min_s max_s direct_gap flow_gap max_cluster worst "
        "density z_density kinetic z_kinetic certificate A h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )
    write(
        a.out / "radial_scalar_terms.csv",
        "dust sample model " + " ".join(labels),
        terms,
    )


if __name__ == "__main__":
    run(Bench(options()))
