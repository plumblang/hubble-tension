"""Bracket minimax radial fits when 0 <= d ln H / d ln(1+z) <= 2 throughout."""

import numpy as np

from continuation import Z, coordinate
from radial_minimax import BANDS, Experiment, Linear, summary
from radial_network import inputs, panels
from releases import MODELS, options, write
from separation import narrow

# isort: split
from monotone import Form, atoms
from physics import bernstein, partition
from shape import derivative_matrix

DENSE = [f"b{i}_12_123456789abc" for i in range(6)] + [
    f"p{i}_123456789" for i in range(1, 5)
]
COMPACT = ["p1_148", "b4_05_12345"]
TARGETS = DENSE + COMPACT
PIECES = 128
CUSHION = 1.0e-8


def subdivide(n, end, parts):
    # Map the degree-n basis to [0,end], including the continued domain.
    full = np.zeros((n + 1, n + 1))
    for j in range(n + 1):
        full[j, : j + 1] = bernstein(end, j)[0]
    return partition(n, parts).reshape((-1, n + 1)) @ full


def cap(m, parts, inner):
    # F=E^e. All coefficients and derivatives are nonnegative. To control the
    # other slope face, bound the excess of the secant over 2eF - dF/dln x.
    t = np.linspace(0.0, np.log1p(Z), parts + 1)
    x = np.exp(t)
    A = atoms(x - 1 + 1j * 1e-20 * x)
    top = 2 * m.root
    G = top * A.real - A.imag / 1e-20
    if inner:
        r = np.array([3, 0.5, 1, 2])
        # Upper bounds on second derivatives w.r.t. ln x for each atom.
        M = np.r_[
            np.maximum(0, (top - r) * r**2) * (1 + Z) ** r,
            2 * top,
            0,
            0,
            4 * (top + 2),
            3 * np.e,
        ]
        G -= M * t[1] ** 2 / 8
    return np.c_[np.full(len(x), top), G[:, m.support]]


def slopes(m, parts, inner):
    if isinstance(m, Form):
        G = cap(m, parts, inner)
    else:
        end = coordinate(Z, m.p)[0]
        D = derivative_matrix(m.p, m.n)
        R = (
            subdivide(m.n, end, parts)
            if inner
            else bernstein(np.linspace(0, end, parts + 1), m.n)
        )
        G = narrow(m, np.vstack([R @ D, R @ (2 * np.eye(m.n + 1) - D)]))
    if inner:
        G[:, 0] -= CUSHION
    return G


class Bounded(Linear):
    def __init__(self, X, m, parts, inner):
        super().__init__(X, m)
        face = slopes(m, parts, inner)
        self.control = np.vstack([self.control, face])
        self.names.extend(f"slope{i}" for i in range(len(face)))
        if not np.isfinite(self.observed(self.start)):
            trial, cert = self.step(max(X.y / X.s) + 1)
            if cert or not np.isfinite(self.observed(trial)):
                raise ValueError((m.label, "slope box empty or unresolved"))
            self.start = trial


def run(a):
    X = Experiment(dict(panels(inputs(a.out)[0]))["all"])
    rows, weights, audits = [], [], []
    for k in TARGETS:
        m = MODELS[k]
        for parts in (PIECES, 2 * PIECES, 4 * PIECES):
            l = Bounded(X, m, parts, False)
            _, (w, ids, u, bound) = l.solve()
            r = Bounded(X, m, parts, True)
            theta, _ = r.solve()
            width, edge = X.compute(m, theta)
            margin = (r.control @ np.r_[1.0, theta[1:]]).min()
            if margin < -1.0e-10 or width < w:
                raise ValueError((k, margin, width, w))
            audits.append([k, parts, w, width, width - w, margin, edge])
            print(k, parts, w, width, width - w, flush=True)
            if width - w < 5e-5:
                break
        rows.append(summary(X, "bounded", k, theta, w))
        weights.extend(
            [k, l.names[j], j, format(w, ".17g"), format(x, ".17g"), bound, parts]
            for j, x in zip(ids, u, strict=True)
        )
    write(a.out / "radial_bounded.csv", BANDS, rows)
    write(
        a.out / "radial_refine.csv",
        "model parts lower upper gap margin limiting",
        audits,
    )
    write(
        a.out / "radial_bounded_separation.csv",
        "model term j lower weight cap parts",
        weights,
    )


if __name__ == "__main__":
    run(options())
