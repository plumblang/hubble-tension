"""Check single-mode proxy inequalities, conditional on numerical transfer."""

from growth_proof import HEADER, source
from radial_transfer import CONES
from releases import options

# isort: split
from resolution import extra, proof

INTRO = """-- Whitened affine residuals from radial_transfer_design.csv.
-- mode0 means smooth growth. For a nonzero integer n, moden means
-- a single mode k=n/1000 h/Mpc with zero initial field perturbations.
-- Using a common k at all redshifts is a diagnostic proxy. Real survey
-- window response, background, mode evolution, covariance and reduction
-- are premises. Never multiply the overlapping likelihoods.
-- The initial (D,F)=(x+y,l*x+h*y) with x,y>=0 spans rates in [l,h].
-- mixed=[1/2,3/2], regular=[0,1], half=[1/2,1]. A conflict checks
-- positive definiteness of a weighted quadratic necessary to exclude
-- every such pair at this fixed background. See growth_proof.py.
"""


def checks(out):
    tag = "radial_transfer"
    return INTRO + source(out, tag, CONES).removeprefix(
        HEADER.replace("growth_design.csv", tag + "_design.csv")
    )


if __name__ == "__main__":
    a = options(extra)
    proof(a, "transfer.plumb", checks(a.out), "radial_transfer_checks.csv")
