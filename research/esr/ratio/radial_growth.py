"""Growth predictions of the calibrated radial scalar completions."""

from math import comb
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BPoly

from cluster_fit import table
from continuation import Z, coordinate
from control_growth import Field
from control_growth import run as signals
from growth_intersection import run as challenges
from radial_bounded import subdivide
from radial_evaluate import parameters
from releases import MODELS, options

# isort: split
from growth import Background


class PolynomialField(Field):
    def __init__(self, tag, r, d):
        super().__init__(tag, r, d)
        m = r.model
        end, self.L = coordinate(Z, m.p)
        # Degree-elevate all three derivatives to evaluate all four in one
        # Bernstein call without cancellations in high monomial powers.
        p = subdivide(m.n, end, 1) @ m.coefficients(r.theta)
        columns = [p]
        for j in range(1, 4):
            p = np.diff(p) * (m.n - j + 1) / end
            values = np.array([comb(m.n - j, i) for i in range(m.n - j + 1)]) * p
            elevated = np.convolve(values, [comb(j, i) for i in range(j + 1)])
            columns.append(elevated / [comb(m.n, i) for i in range(m.n + 1)])
        self.piece = BPoly(np.stack(columns, axis=1)[:, None, :], [0.0, end])

    def derivatives(self, N, mass):
        p = self.r.model.p
        u = -np.expm1(p * N) / (p * self.L) if p else -N / self.L
        v = -np.exp(p * N) / self.L
        P, P1, P2, P3 = np.moveaxis(self.piece(u), -1, 0)
        a = P1 * v / P
        b = (P2 * v * v) / P + p * a
        c = P3 * v**3 / P + 3 * p * b - 2 * p * p * a
        log1 = -2 * (1 + p + a)
        log2 = -2 * (b - a * a)
        log3 = -2 * (c - 3 * a * b + 2 * a**3)
        F = np.exp(-2 * (1 + p) * N) / P**2
        return F, F * log1, F * (log1**2 + log2), F * (log1**3 + 3 * log1 * log2 + log3)


def histories(a):
    for r in table(a.out / "radial_joint.csv"):
        if r["slope"] == "1" and r["mode"] == "linked" and r["model"] == "lcdm":
            t = parameters(r)
            fit = SimpleNamespace(model=MODELS["lcdm"], theta=t, amp=[float(r["A"])])
            yield r["sample"], "lcdm", "dust", Background("lcdm", fit, t[1])
    for r in table(a.out / "radial_scalar.csv"):
        m = MODELS[r["model"]]
        x = SimpleNamespace(model=m, theta=parameters(r), amp=[float(r["A"])])
        d = float(r["dust"])
        code = f"dust{round(100 * d):03d}"
        yield r["sample"], m.label, code, PolynomialField(code, x, d)


def groups(a):
    for row in histories(a):
        yield "radial", *row


if __name__ == "__main__":
    a = options()
    signals(a, histories, "radial")
    challenges(a, groups, ("radial",), "radial_growth")
