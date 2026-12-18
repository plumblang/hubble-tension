"""Minimum necessary cost under the radial bands, slope bound and a canonical field."""

import numpy as np

from cluster_fit import table
from continuation import Z, coordinate
from radial_evaluate import parameters
from radial_network import FIDS, SPEED, inputs

# isort: split
from physics import bernstein
from shape import derivative_matrix


def tangent(m, z, t, d):
    u, _ = coordinate(z, m.p)
    P = bernstein(u, m.n)
    D = P @ derivative_matrix(m.p, m.n)
    g = (1 + z) ** (1 - 2 * m.p)
    # On P>0, P^3 >= 3 t^2 P - 2 t^3. X=A*(1,q1,...).
    B = 3 * t[:, None] ** 2 * P
    B[:, 0] -= 2 * t**3
    return D - 1.5 * d * g[:, None] * B


def rate_faces(m, data, w):
    def B(z):
        u, _ = coordinate(z, m.p)
        return (1 + z) ** (-1 - m.p) * bernstein(u, m.n)[0]

    result = []
    for key, p in data.items():
        if key == "bc03":
            # One H0 for the clocks, relaxed here to any positive normalization.
            for i in p:
                for j in p:
                    if i == j:
                        continue
                    K = (j.value + w * j.sd) * B(j.z) - (i.value - w * i.sd) * B(i.z)
                    result.append(("rate", f"clock_{i.i}_{j.i}", K + 1.0e-9, 0.0))
            continue
        for q in p:
            lo, hi = q.value - w * q.sd, q.value + w * q.sd
            if q.direct:
                lo, hi = SPEED / (FIDS * hi), SPEED / (FIDS * lo)
            result.extend(
                [
                    ("rate", f"{key}_{q.i}_lo", B(q.z) + 1.0e-11, lo - 1.0e-8),
                    ("rate", f"{key}_{q.i}_hi", -B(q.z) + 1.0e-11, -hi - 1.0e-8),
                ]
            )
    return result


class Gates:
    def __init__(self, a):
        self.data = inputs(a.out)[0]
        self.refits = table(a.out / "radial_scalar.csv")

    def configure(self, m, d, width, segment=None):
        self.rows = rate_faces(m, self.data, width)
        if segment is not None:
            v = np.eye(m.n + 1)[0]
            left, right = segment
            self.rows.extend(
                [("extra", "A_min", v, left), ("extra", "A_max", -v, -right)]
            )
        self.d = d
        self.m = m
        self.z = z = np.unique(
            np.r_[np.linspace(0, Z, 129), [q.z for v in self.data.values() for q in v]]
        )
        u, _ = coordinate(z, m.p)
        self.P = bernstein(u, m.n)
        S = self.P @ (2 * np.eye(m.n + 1) - derivative_matrix(m.p, m.n))
        self.add(S, "slope")
        self.add(self.P, "positive")
        for i, om in enumerate((0.30, max(0.01, d))):
            q = (1 + z) ** (1 + m.p) / np.sqrt(1 + om * ((1 + z) ** 3 - 1))
            self.add(tangent(m, z, q, d), f"kinetic{i}")
        for r in self.refits:
            if r["model"] == m.label and float(r["dust"]) == d:
                q = self.P @ m.coefficients(parameters(r))
                self.add(tangent(m, z, q, d), "repair_" + r["sample"])
        return self

    def add(self, B, name):
        self.rows.extend(
            ("rate", f"{name}_{i}", p + 1.0e-10, 0.0) for i, p in enumerate(B)
        )

    def faces(self, m):
        if m != self.m:
            raise ValueError("wrong basis")
        return self.rows
