"""Signed measurements constraining the Bernstein continuations at 2.81."""

import numpy as np

from cluster_fit import table
from continuation import extension
from high_forest import Z, variants
from joint import Bench
from predictions import FOREST_CUT
from releases import DH, DM, Block, options
from separation import Gaussian, Limits, sweep
from separation_proof import HEADER, source

# isort: split
from histories import basis
from resolution import extra, proof

NOTE = (
    HEADER.split("-- Stretch")[0]
    + """-- In addition to the earlier 57 conditions, extend the unchanged
-- polynomial and its integral to z = 2.81. Include the Gaussian
-- projection of the combined split forest extraction and the
-- separate AP and marginal limits. See high_chains.csv.
"""
)
PREFIX = "high_separation"


class Extended(Limits):
    def __init__(self, b, data):
        super().__init__(b)
        n = len(self.z)
        if self.z[-1] >= Z:
            raise ValueError("append a higher redshift")
        self.z = np.r_[self.z, Z]
        for g in self.gaussian:
            g.index = g.index + (g.index >= n).astype(int)
        self.fixed = [(k, np.r_[v[:n], 0.0, v[n:], 0.0], u) for k, v, u in self.fixed]
        self.measurement = Block(np.full(2, Z), data.y, data.c, np.array([DH, DM]))
        idx = np.array([n, 2 * n + 1])
        self.gaussian.append(
            Gaussian("split281", self.measurement, np.sqrt(FOREST_CUT), idx)
        )
        for k, key in enumerate(("high_radial", "high_transverse")):
            self.gaussian.append(
                Gaussian(key, self.measurement.subset(np.arange(2) == k), 3.0, idx[[k]])
            )
        l, h = data.limits
        r, d = np.eye(2 * n + 2)[idx]
        self.fixed.extend(
            [("split281_low", d - l * r, 0.0), ("split281_high", h * r - d, 0.0)]
        )

    def matrix(self, m):
        key = ("continued", m)
        if key not in self.basis_values:
            r, d = basis(self.z[:-1], m.p, m.n)
            values, J = extension(m)(np.r_[70.0, np.zeros(len(m.support))])
            u, v = np.c_[values[:2], J[:2, 1:]]

            def narrow(A):
                rest = np.ones(m.n + 1, bool)
                rest[list(m.support)] = False
                return np.c_[A[:, rest].sum(axis=1), A[:, ~rest]]

            self.basis_values[key] = np.vstack([narrow(r), u, narrow(d), v])
        return self.basis_values[key]


def pending(out):
    return sorted(
        {
            r["model"]
            for r in table(out / "high_fit.csv")
            if r["seed"] == "open" and r["model"].startswith("b")
        }
    )


def parse(p):
    extra(p)
    p.add_argument("--fit", action="store_true")


def run(args):
    b = Bench(args)
    limits = Extended(b, next(variants(args)))
    if args.fit:
        sweep(args.out, limits, PREFIX, pending(args.out))
    else:
        proof(
            args,
            "obstruction.plumb",
            source(b, limits, PREFIX, NOTE),
            "high_separation_checks.csv",
        )


if __name__ == "__main__":
    run(options(parse))
