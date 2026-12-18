"""Replay all refit points through every preceding geometry check."""

from collections import defaultdict

import numpy as np

from cluster_fit import table
from joint import Bench, ratio
from pair_verify import Orbit, save, verify
from releases import options

# isort: split
from resolution import extra


def cases(a):
    groups = defaultdict(list)
    for row in table(a.out / "matter_refit.csv"):
        label = "_".join(row[k] for k in ("law", "branch", "metric"))
        t = np.array([float(row[k]) for k in ("h", "omega", "b")])
        if abs(ratio(Orbit, t) - float(row["R"])) > 1.0e-9:
            raise ValueError("changed ratio")
        groups[row["law"]].append(("orbit", label, "mapped", t, float(row["scale"])))
    return groups


if __name__ == "__main__":
    a = options(extra)
    b = Bench(a)
    rows = []
    for key, group in cases(a).items():
        print(key, len(group), flush=True)
        rows.extend(verify(b, group, "matter_" + key))
    save(a, rows, "matter_native.csv")
