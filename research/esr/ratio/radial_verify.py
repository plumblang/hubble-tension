"""Test the same radial witnesses against the earlier overlapping conditions."""

from joint import Bench
from pair_verify import save, verify
from radial_shared_proof import points
from releases import MODELS, options

# isort: split
from resolution import extra

if __name__ == "__main__":
    a = options(extra)
    archive = verify(Bench(a), list(points(a)), "radial_link", models=MODELS)
    save(a, archive, "radial_shared_native.csv")
