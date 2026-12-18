"""Verify slope inversion and the marker-based reconstruction conditionally."""

from ratio_proof import claim
from releases import options
from relic import extract

# isort: split
from resolution import extra, proof

TEXT = """-- CORN 2608.10163v2, eqs. 6-7. Fixed positive rate branch at z=0.15.
-- Galaxies trace a common formation cohort. Fixed Dn per Gyr, no evolution.
-- Assume Gaussian error on the redshift slope and reported total statistical
-- uncertainty. y=1/H in Mpc s/km, K converts y to Gyr. No priors on H.
def K = 977.7922216807892
def mag = 0.33
def err = 0.2
def age_slope = 0.033
def slope_abs(y,a) = K*y*a/1.15
def center = age_slope*K/(1.15*mag)
def res(y) = (slope_abs(y,age_slope)-mag)/err
def crit = 3.841458820694124
claim inversion:
  85.02<center and center<85.03 and
  res(1/center)==0 and
  res(1/52.94)>1 and res(1/52.95)<1 and
  res(1/215.83)>-1 and res(1/215.84)<-1
  expect conditional_result
  by exact_rational
claim excluded_below:
  res(1/38.86)>0 and res(1/38.86)^2>crit and res(0)^2==2.7225
  expect conditional_result
  by exact_rational
claim accepted_tail: forall y in [0,0.02572], res(y)^2<crit
  expect conditional_result
  by interval_enclosure
claim tail_start: 1/38.89 < 0.02572 and res(1/38.87)^2 < crit
  expect conditional_result
  by exact_rational
claim slope_vs_expansion: forall h in [70.99,88.32],
  res(1/h)^2 < 0.107
  expect conditional_result
  by interval_enclosure

-- Conditional sensitivity only. Digitised marker columns, vertical caps and
-- axis ticks from Fig. 4. Weight proportional to inverse squared full span.
def red(x) = 0.06+0.17*(x-190)/1460
def dn(l,h) = 2.25-0.95*((l+h)/2-30)/877
def w(l,h) = 1/(h-l)^2
"""


def source(a):
    text = TEXT
    markers, _ = extract(a)
    terms = {"weight": "1", "sx": "x", "sy": "y", "sxx": "x^2", "sxy": "x*y"}
    for name, expr in terms.items():
        parts = []
        for x, l, h, *_ in markers:
            v = expr.replace("x", f"red({x})").replace("y", f"dn({l},{h})")
            parts.append(f"w({l},{h})*{v}")
        text += f"def {name} = " + " + ".join(parts) + "\n"
    text += """def det = weight*sxx-sx^2
def fitted = (weight*sxy-sx*sy)/det
def zero = (sy-fitted*sx)/weight
"""
    text += claim(
        "medians",
        """weight>0 and det>0 and
    weight*zero+fitted*sx==sy and zero*sx+fitted*sxx==sxy and
    -0.32358<fitted and fitted<-0.32357 and 2.00386<zero and zero<2.00387""",
        "exact_rational",
    )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "relic.plumb", source(args), "relic_checks.csv")
