"""Use the same spectator tests after forcing the exact three-window prediction."""

from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BPoly

from cluster_fit import table
from control_growth import Field, run
from local_refit import BENT
from releases import MODELS, options

# isort: split
from histories import coordinate


class PolynomialField(Field):
    def __init__(self, tag, r, dust):
        super().__init__(tag, r, dust)
        self.p = r.model.p
        self.L = coordinate(0, self.p)[1]
        basis = BPoly(
            r.model.coefficients(r.theta)[:, None], [0.0, 1.0], extrapolate=True
        )
        self.terms = [basis.derivative(i) for i in range(4)]

    def derivatives(self, N, mass):
        p = self.p
        u = -np.expm1(p * N) / (p * self.L)
        v = -np.exp(p * N) / self.L
        q, d1, d2, d3 = [f(u) for f in self.terms]
        if np.min(q) <= 0:
            raise ValueError("nonpositive polynomial")
        a = d1 * v / q
        b = d2 * v**2 / q + p * a
        c = d3 * v**3 / q + 3 * p * d2 * v**2 / q + p**2 * a
        d = -2 * (1 + p) - 2 * a
        e = -2 * (b - a * a)
        g = -2 * (c - 3 * a * b + 2 * a**3)
        F = np.exp(-2 * (1 + p) * N) / q**2
        return F, F * d, F * (d * d + e), F * (d**3 + 3 * d * e + g)


def histories(a):
    # One direction only. Enforce the same ruler and avoid counting
    # exact shape-only copies as additional tests.
    for row in table(a.out / "window_recovery.csv"):
        k, s, law = row["model"], row["sample"], row["law"]
        if row["mode"] != "same_ruler" or row["seed"] == "open" or law == "continued":
            continue
        t = np.array(
            [float(row[p]) for p in ["h", *[f"p{i}" for i in range(1, 13)]] if row[p]]
        )
        r = SimpleNamespace(model=MODELS[k], theta=t, amp=[float(row["amplitude"])])
        if k == "cpl":
            bg = Field(law, r, t[1])
        elif k == "fluid":
            bg = Field(law, r, 0.25)
        elif k in ("b4_05_12345", BENT):
            bg = PolynomialField(law, r, 0.25)
        else:
            raise ValueError("unsupported case")
        yield s, k, law, bg


if __name__ == "__main__":
    run(options(), histories, "window")
