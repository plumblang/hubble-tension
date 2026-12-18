"""Pass all 12 targeted cluster refits through the unchanged 61 tests."""

import numpy as np

from cluster_fit import table
from joint import Bench
from pair_verify import save, verify
from releases import MODELS, options

# isort: split
from resolution import extra


def points(a):
    for row in table(a.out / "gas_refit.csv"):
        name = row["sample"] + "_" + row["model"]
        t = np.array(
            [float(row[k]) for k in ["h", *[f"p{j}" for j in range(1, 13)]] if row[k]]
        )
        yield "gas", name, row["model"], t, float(row["scale"])


if __name__ == "__main__":
    a = options(extra)
    rows = verify(Bench(a), list(points(a)), "gas", models=MODELS)
    save(a, rows, "gas_native.csv")
