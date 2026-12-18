"""Try to exclude whole polynomial families in the reverse synthetic experiment."""

from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from cluster_fit import table
from control_design import logs, windows
from high_forest import variants
from high_separation import NOTE, Extended
from joint import MAIN, Bench
from releases import MODELS, options, write
from resolving import retained
from resolving_refit import BOUND, INDEX, I, J, basis
from separation import sweep
from separation_proof import part

# isort: split
from resolution import extra, proof

TRIALS = {"matches": 2, "overlaps": 4}
HEADER = (
    NOTE
    + """
-- Additionally require a synthetic triplet. m_i is its mean inverse
-- rate in bin i, B_i the candidate's linear mean row. Include the six
-- necessary homogeneous halfspaces exp(p*0.005) B_j/m_j - B_i/m_i.
-- p=2 for matching fixed central readings, 4 for overlapping two
-- bounded predictions. The new normalization is free. No likelihood
-- for these synthetic observations. The window projection is external.
"""
)


class Trial(Extended):
    def configure(self, mu, power):
        self.mu = mu
        self.limit = np.exp(power * BOUND)
        self.binfaces = {}

    def faces(self, m):
        if m not in self.binfaces:
            M = basis(m, 64) / self.mu[:, None]
            if np.max(abs(M - basis(m, 32) / self.mu[:, None])) > 1e-11:
                raise ValueError("bin disagreement")
            names = [
                ("design", f"trial_{i}_{j}", self.limit * M[j] - M[i] + 1e-9, 0.0)
                for i, j in zip(I, J, strict=True)
            ]
            self.binfaces[m] = names + super().faces(m)
        return self.binfaces[m]


def setups(b):
    a = b.args
    limits = Trial(b, next(variants(a)))
    data = retained(a)
    points = table(a.out / "resolving_joint.csv")
    for mock in MAIN:
        mu = np.exp(logs(MODELS["lcdm"], data[mock, "lcdm"][1], windows(64))[INDEX])
        for name, power in TRIALS.items():
            candidates = {k for s, k in data if k.startswith("b")}
            for r in points:
                if r["mock"] != mock:
                    continue
                if (
                    r["cluster_ok"] != "1"
                    or max(abs(mu - [float(r[q]) for q in ("low", "mid", "high")]))
                    > 1e-8
                ):
                    raise ValueError("different mock")
                if r[name] == "1":
                    candidates.discard(r["model"])
            limits.configure(mu, power)
            yield mock, name, limits, sorted(candidates)


def conditions(a, b):
    fields = {
        "": "model group lower upper source",
        "_weights": "model block row weight",
        "_faces": "model key weight",
    }
    rows = {k: [] for k in fields}
    for mock, name, limits, keys in setups(b):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            sweep(root, limits, "attempt", keys)
            for suffix, cols in fields.items():
                path = root / ("attempt" + suffix + ".csv")
                rows[suffix].extend(
                    [mock, name, *[r[c] for c in cols.split()]] for r in table(path)
                )
    for suffix, cols in fields.items():
        write(
            a.out / ("resolving_cone" + suffix + ".csv"),
            "mock rule " + cols,
            rows[suffix],
        )


def source(a, b):
    groups = []
    for suffix in ("", "_weights", "_faces"):
        g = defaultdict(list)
        for r in table(a.out / ("resolving_cone" + suffix + ".csv")):
            g[r["mock"], r["rule"], r["model"]].append(r)
        groups.append(g)
    result, weights, faces = groups
    if not result or set(result) != set(weights) or set(result) != set(faces):
        raise ValueError("incomplete cone evidence")
    text = HEADER
    for mock, name, limits, keys in setups(b):
        for k in keys:
            idx = (mock, name, k)
            if idx not in result:
                continue
            (row,) = result.pop(idx)
            if not any(r["key"].startswith("trial_") for r in faces[idx]):
                raise ValueError("experiment missing")
            text += part(k, limits, weights[idx], faces[idx], row).replace(
                k, "_".join(idx)
            )
    if result:
        raise ValueError("untraced exclusion")
    return text


def parse(p):
    extra(p)
    p.add_argument("--fit", action="store_true")


if __name__ == "__main__":
    a = options(parse)
    b = Bench(a)
    if a.fit:
        conditions(a, b)
    else:
        proof(a, "disjoint.plumb", source(a, b), "resolving_cone_checks.csv")
