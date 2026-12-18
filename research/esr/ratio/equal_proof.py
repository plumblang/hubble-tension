"""Certify box-boundary and fiducial-proxy arithmetic, conditional on transfer."""

from equal_boxes import START, read, reference
from ratio_proof import claim
from releases import DH, DM, LOW, basis, options, pick, unified

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Melia, Qin and Zhang, Fig. 5 and eq. 13. Flat FLRW, point redshifts,
-- positive H and fixed solid angle. Conditional on equal volume-averaged
-- selected densities. Omitting common c/H0, angle and factor 1/3.
def V(t,w) = integral(z in range(0,t), 1/sqrt(1+w*((1+z)^3-1)))^3
def U(t) = ln(1+t)^3
def C(t,r) = U(t+0.1*(1+r))-2*U(t+0.1)+U(t)
def L(t,r,w) = V(t+0.1*(1+r),w)-2*V(t+0.1,w)+V(t,w)
claim box_identity: forall a in [0,2], forall b in [0,2], forall d in [0,2],
  (d^3-b^3)-(b^3-a^3) == d^3-2*b^3+a^3
  expect conditional_result
  by exact_symbolic
-- If volume or effective density can change, counts alone are degenerate.
def count(n,v) = n*v
claim rescale: forall n in [0.1,10], forall v in [0.1,10], forall u in [0.1,10],
  count(n*v/u,u) == count(n,v)
  expect conditional_result
  by exact_symbolic
"""


def roots():
    text = HEADER
    for k, w in (("coast", None), ("dust", 1), ("table", 0.22)):
        for j, (t, r) in enumerate(zip(START, reference(w), strict=True)):
            lo, hi = lit(round(r - 0.00002, 6)), lit(round(r + 0.00002, 6))
            mode = "interval_enclosure"
            expr = f"C({t},{lo}) < 0 and C({t},{hi}) > 0"
            if w is not None:
                mode = "certified_quadrature"
                expr = f"L({t},{lo},{w}) < 0 and L({t},{hi},{w}) > 0"
            for label, part in zip(("lo", "hi"), expr.split(" and "), strict=True):
                text += claim(f"{k}_{j}_{label}", part, mode)
    return text


def source(a):
    _, n = read(a)
    d, *_ = basis(a)
    b = pick(d, (LOW, DM), (LOW, DH)).with_block(
        pick(unified(a)["narrow"], (1.49, DM), (1.49, DH))
    )
    text = roots()
    text += """-- Figure 3 digitization only. Interpolate reported density linearly,
-- convert back to counts with fiducial flat Omega_m=0.315. Use the two
-- transverse points with one comoving ruler. No absolute distance.
def vpoint(t) = integral(z in range(0,t), 1/sqrt(1+0.315*((1+z)^3-1)))^2
    /sqrt(1+0.315*((1+t)^3-1))
"""
    for key, x in zip(("ml", "hl", "mh", "hh"), b.y, strict=True):
        text += f"def {key} = {lit(x)}\n"
    text += f"""def nl = 0.44*{lit(n[4, 1])}+0.56*{lit(n[5, 1])}
def nh = 0.6*{lit(n[12, 1])}+0.4*{lit(n[13, 1])}
def R = nh*vpoint(1.49)/(nl*vpoint(0.706))*(ml/mh)^2
"""
    for j, part in enumerate(
        ("0.5990<R", "R<0.5991", "0.8944<R*hl/hh", "R*hl/hh<0.8946")
    ):
        text += claim("interpolation_" + str(j), part, "certified_quadrature")
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "equal.plumb", source(args), "equal_checks.csv")
