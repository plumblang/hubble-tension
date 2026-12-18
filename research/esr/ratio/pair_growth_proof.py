"""Reuse the exact quadratic certificate for the completed lens pairs."""

from growth_proof import source
from releases import options

# isort: split
from resolution import extra, proof

if __name__ == "__main__":
    a = options(extra)
    proof(a, "modes.plumb", source(a.out, "pair_growth"), "pair_growth_checks.csv")
