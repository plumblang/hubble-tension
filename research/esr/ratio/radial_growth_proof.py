"""Reuse the exact quadratic certificate for the calibrated radial scalar histories."""

from growth_proof import source
from releases import options

# isort: split
from resolution import extra, proof

if __name__ == "__main__":
    a = options(extra)
    proof(a, "modes.plumb", source(a.out, "radial_growth"), "radial_growth_checks.csv")
