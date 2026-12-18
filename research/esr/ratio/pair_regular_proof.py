"""Exact initial-condition and common-amplitude checks for the projective family."""

from collections import defaultdict
from fractions import Fraction as F

from cluster_fit import table
from growth_proof import HEADER, block, case, negative, positive
from pair_field_proof import HEADER as COSMOLOGY
from pair_refit import BEGIN
from pair_regular import shapes
from ratio_proof import claim
from regular_proof import coefficients
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

INTRO = """-- No decaying mode, a GR dust source and a smooth residual satisfying
-- the null energy condition are additional premises for the regular cases.
-- The comparison with a constant residual and the integral series are
-- derived in METHODS. Check the instantaneous dust fractions and the
-- enclosures of the series, then the six printed matrices. The matrices
-- and the comparison with earlier times are external premises.
-- D=x+y and F=ceiling*y with x,y nonnegative. Use lower ceilings for
-- positive regular cases, upper ceilings for exclusions.
""" + HEADER[HEADER.index("-- The background") : HEADER.index("-- The nonnegative")]
N = 18


def polynomial():
    c = F(1)
    terms = ["1"]
    for i, b in enumerate(coefficients(N), 1):
        c -= b
        terms.append(f"{lit(c)}*(1-u)^{i}")
    return (
        "def series(u) = " + " + ".join(terms) + "\n"
        f"def tail(u) = (1-u)^{N + 1}/u\n"
        "def mu(d,w,b) = d*3.81^3/(base(3.81,w)*(1+b*chi(2.81,w))^4)\n"
    )


def key(r):
    return r["stage"], r["side"], r["law"]


def source(a):
    text = INTRO + COSMOLOGY.split("-- Conditional calculus")[0] + polynomial()
    prior = {key(r): r for r in table(a.out / "pair_initial.csv")}
    for tag, side, law, bg in shapes(a):
        k = tag, side, law
        label = "_".join(k)
        u = bg.coefficients(BEGIN)[1]
        t = prior[k]
        w, b = bg.r.theta[1:]
        value = f"mu({lit(bg.om)},{lit(w)},{lit(b)})"
        lo, hi = lit(u - 1e-9), lit(u + 1e-9)
        text += claim("density_lower_" + label, f"{lo}<{value}", "certified_quadrature")
        text += claim(
            "density_upper_" + label,
            f"{value}<{hi}",
            "certified_quadrature",
        )
        text += claim(
            "growth_" + label,
            f"0<{lo} and {hi}<1 and\n"
            f"    {t['lower']} < 2.5/(series({lo})+tail({lo}))-1.5*{hi} and\n"
            f"    2.5/series({hi})-1.5*{lo} < {t['upper']}",
            "exact_rational",
        )

    def model(r, epoch):
        return dict(r, sample=r["side"], model=epoch)

    matrices, budgets = defaultdict(list), defaultdict(list)
    for r in table(a.out / "pair_matrices.csv"):
        matrices[case(model(r, r["epoch"])) + "_" + r["data"]].append(r)
    for r in table(a.out / "pair_limits.csv"):
        budgets[key(r), r["choice"]].append(r)
    text += "".join(block(k, M) for k, M in matrices.items())
    for r in table(a.out / "pair_regular.csv"):
        choice = r["choice"]
        inside = {"inside": True, "conflict": False}[r["result"]]
        ceiling = "1"
        if choice.startswith("regular"):
            ceiling = prior[key(r)]["lower" if inside else "upper"]
        v = budgets.pop((key(r), choice))
        if len(v) != 6 or F(ceiling) != F(r["ceiling"]):
            raise ValueError("changed cone")
        prompt = model(r, "local" if choice == "local" else "full")
        text += (positive if inside else negative)(prompt, v, (0.0, float(ceiling)))
    if budgets:
        raise ValueError("missing test")
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "initial.plumb", source(args), "pair_regular_checks.csv")
