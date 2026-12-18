"""Pass each scalar history through the same 61 geometry comparisons."""

from cluster_fit import table
from joint import Bench
from pair_verify import save, verify
from radial_evaluate import parameters
from releases import MODELS, options

# isort: split
from resolution import extra


def points(a):
    for r in table(a.out / "radial_scalar.csv"):
        key = f"{r['sample']}_d{round(100 * float(r['dust']))}_{r['model']}"
        yield "physical", key, r["model"], parameters(r), float(r["A"])


if __name__ == "__main__":
    a = options(extra)
    archive = verify(Bench(a), list(points(a)), "radial_repaired", models=MODELS)
    save(a, archive, "radial_repaired_native.csv")
