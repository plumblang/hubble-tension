"""Three necessary inequalities for the expanding dust + Lambda growing mode."""

from fractions import Fraction as F
from itertools import pairwise

from forest_proof import ALGEBRA
from forest_ratio import cases
from growth_intersection import CUTS, IDS, PV
from ratio_proof import claim
from releases import Library, options

# isort: split
from render import literal as lit
from resolution import extra, proof

N = 16
GRID = ("0.2752", "0.28", "0.29", "0.32", "0.4", "1")
HEADER = """-- Nominal separate cuts. Not a joint test or a significance.
-- Add smooth subhorizon GR dust with a regular growing solution and
-- a cosmological constant. Same positive sigma8 convention for QSO
-- and velocity. Flat distances, common positive radial/transverse scale.
-- The growing integral, series, monotonicity and tail bound are derived
-- in METHODS. Here evaluate the bounds at all cell ends and the support
-- plane of the reported quasar ellipsoid. No distance scale is supplied.
def fq(w) = integral(t in range(0,1.48), sqrt(e2(w,1.48)/e2(w,t)))
def tval(w,z) = (1-w)/e2(w,z)
claim q_order: forall w in [0,1], forall v in [0,1], forall t in [0,1.48],
  e2(v,1.48)*e2(w,t)-e2(w,1.48)*e2(v,t) ==
    (v-w)*(1.48-t)*(2.48^2+(1+t)*2.48+(1+t)^2)
  expect conditional_result
  by exact_symbolic
"""


def coefficients(n):
    c = F(1)
    for k in range(1, n + 1):
        b = 2 * c / (6 * k + 5)
        yield b
        c -= b


def series():
    bs = list(coefficients(N + 1))
    terms = ["1", *(f"{lit(b)}*3/2*t^{i}" for i, b in enumerate(bs[:-1], 1))]
    return f"""def lower(t) = (1-t)*({" + ".join(terms)})
def upper(t) = lower(t)+3/2*{lit(bs[-1])}*t^{N + 1}
"""


def source(a):
    case = next(c for c in cases(a) if c.name == "combined")
    if len(case.y) != 1 or abs(case.bounds(3)[0] - 4.434) > 1.0e-12:
        raise ValueError("changed forest")
    g = Library(a.std).block(IDS["qso"])
    if list(g.y) != [30.21, 13.23, 0.462] or PV["said"] != (0.035, 0.338, 0.027):
        raise ValueError("axes")
    text = ALGEBRA + HEADER + series()
    text += claim(
        "forest_floor", "measured(0.2752)<4.572-3*0.046", "certified_quadrature"
    )
    text += claim("quasar_floor", "fq(0.2752)>2.2845", "certified_quadrature")
    text += """def lam = 0.023
def qlo = 2.2845
def smax = 0.391
def qmin = 0.943*smax
"""
    v = ["(-lam)", "(lam*qlo)", "1"]
    text += (
        "def mean = "
        + " + ".join(f"{lit(y)}*{w}" for y, w in zip(g.y, v, strict=True))
        + "\n"
    )
    text += (
        "def varq = "
        + " + ".join(
            f"({lit(g.cov[i, j])})*{u}*{w}"
            for i, u in enumerate(v)
            for j, w in enumerate(v)
        )
        + "\n"
    )
    text += claim(
        "said_support",
        f"smax>0.338 and (smax-0.338)^2>{lit(CUTS['said'])}*0.027^2",
        "exact_rational",
    )
    text += claim(
        "quasar_support",
        f"lam>0 and mean>qmin and varq>0 and (mean-qmin)^2>{lit(CUTS['qso'])}*varq",
        "exact_rational",
    )
    for i, (lo, hi) in enumerate(pairwise(GRID)):
        text += claim(
            "cell_" + str(i),
            f"""0 < {lo} and {lo} < {hi} and {hi} <= 1 and
    lower(tval({lo},0.035))>0 and
    1.035*upper(tval({hi},1.48)) < 0.942*2.48*lower(tval({lo},0.035))""",
            "exact_rational",
        )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "regular.plumb", source(args), "regular_checks.csv")
