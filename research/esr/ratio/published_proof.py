"""Model-specific ratio ceilings and conditional scalar obstructions."""

from math import ceil, floor

from forest_ratio import cases
from published_shapes import inverse, value
from ratio_proof import claim
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

ALGEBRA = """-- Flat positive histories on 0 <= z <= 2.5 with one shape.
-- y=ln(E^2). For both models y_p(z) is increasing in z, so the
-- integral of H(2.33)/H(t) rises with p and H(0.7)/H(1.5) falls.
-- The calculus, inverse ordering and estimator interpretation are premises.
-- Input F endpoints and covariance brackets are checked by survivors.plumb.
-- The optional matter test fixes GR, flatness, separately conserved dust
-- and a residual canonical scalar. J = (rho_X+p_X)/rho_crit,0 must be
-- nonnegative. The point x=1.75 alone gives a necessary condition.
def y_exp(p,z) = p*z
def y_idx(p,z) = ln(1+z)*exp(p*ln(1+z))
def f_exp(p) = 2*(exp(2.33*p/2)-1)/p
def f_idx(p) = integral(t in range(0,2.33), exp((y_idx(p,2.33)-y_idx(p,t))/2))
def r_exp(p) = exp((y_exp(p,0.7)-y_exp(p,1.5))/2)
def r_idx(p) = exp((y_idx(p,0.7)-y_idx(p,1.5))/2)
def cap_exp(p) = p*exp(0.75*p)/(3*1.75^2)
def cap_idx(p) = exp(y_idx(p,0.75))*exp(p*ln(1.75))*(1+p*ln(1.75))/(3*1.75^3)
def rho(f,m) = f-m
def press(f,d) = -d/3-f
def kin(d,m) = -d/3-m
def potential(f,d,m) = f + d/6 - m/2
claim scalar: forall f in [0,200], forall d in [-1000,1000], forall m in [0,50],
    rho(f,m) + press(f,d) == kin(d,m) and
    rho(f,m) - kin(d,m)/2 == potential(f,d,m)
  expect conditional_result
  by exact_symbolic
claim index_order: forall p in [0,3], forall t in [0,1.3],
    exp(p*t)*(2+p*t) > 0 and exp(p*t)*(1+p*t) > 0
  expect conditional_result
  by interval_enclosure
"""


def source(args):
    text = ALGEBRA
    for c in cases(args):
        if c.name not in ("combined", "dr2", "dr2_any"):
            continue
        low, high = c.bounds(3)
        # Match the outward rounding used in the independent F proof.
        low = floor(low * 1e6 - 1) / 1e6
        high = ceil(high * 1e6 + 1) / 1e6
        for name, k in [("exp", "exponential"), ("idx", "indexpower")]:
            key = c.name + "_" + name
            a = floor(inverse(k, low) * 1e6 - 1) / 1e6
            b = ceil(inverse(k, high) * 1e6 + 1) / 1e6
            r = floor(value(k, b) * 1e6) / 1e6
            t = ceil(value(k, a) * 1e6) / 1e6
            text += f"def {key}_left = {lit(a)}\ndef {key}_right = {lit(b)}\n"
            method = "certified_quadrature" if name == "idx" else "interval_enclosure"
            text += claim(key + "_low", f"f_{name}({key}_left)<{lit(low)}", method)
            text += claim(key + "_high", f"f_{name}({key}_right)>{lit(high)}", method)
            condition = f" and {lit(r)} > 0.642892" if c.name == "combined" else ""
            text += claim(
                key + "_brackets",
                f"r_{name}({key}_left) < {lit(t)} and r_{name}({key}_right) > {lit(r)}"
                + condition,
            )
            cap = "0.293" if name == "exp" else "0.272"
            text += claim(
                key + "_dust",
                f"forall p in [0,{lit(b)}], cap_{name}(p) < {cap} and {cap} < 0.30",
            )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "published.plumb", source(args), "published_checks.csv")
