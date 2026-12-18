"""Two incompatible shape bounds. No refit grid, optimum or box tree is required."""

import numpy as np
from scipy.stats import chi2

from cross_survey import Domains
from geometry import calc, panels
from high_forest import Z, variants
from predictions import TAIL
from ratio_proof import claim
from releases import DH, DM, DV, MODELS, Library, options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

# Any fixed direction is valid by the support function of an ellipsoid.
# Chosen near C^-1(A*g-y), rounded. The first uses a free ruler, the
# second an MGS lower limit. Always re-evaluate w^T C w from the data.
DIRECTIONS = {
    "exponential": (
        1.041,
        [
            -35.6567,
            -22.8051,
            -1.8807,
            -2.2943,
            5.3093,
            0.3735,
            5.8392,
            5.6807,
            13.0041,
            0.464,
            1.9169,
            2.0241,
            0.8613,
        ],
    ),
    "indexpower": (
        0.5845,
        [
            -31.0198,
            -19.9708,
            -0.8499,
            0.5964,
            6.5766,
            4.485,
            7.9775,
            7.0332,
            13.6576,
            0.5345,
            1.9077,
            1.4424,
            1.0549,
        ],
    ),
}

HEADER = """-- Conditional whole-interval obstruction for two explicitly continued
-- histories. Flat FLRW, D_M=A*integral(r), D_H=A*r in ruler units,
-- one positive A, the unified DR2 likelihood at budget <=31.6571 and the
-- 2.81 combined posterior treated as a Gaussian in D_H,D_M. The second
-- form also uses the MGS alpha >= 0.96460 implication inside its scan.
-- Transfer, quadrature ordering, differentiation, Cauchy-Schwarz and
-- the monotonicity argument in METHODS.md are premises. No joint p-value.
def r_ex(z) = exp(-1.041*z/2)
def r_ix(z) = exp(-ln(1+z)*exp(0.5845*ln(1+z))/2)
def s_ex(z,p) = z/2
def s_ix(z,p) = (ln(1+z))^2 * exp(p*ln(1+z))/2
def fcut = 6.3698
"""


def bracket(v):
    return [lit(round(v, 6) + a * 2.0e-6) for a in [-1, 1]]


def angular(data):
    h, m = map(lit, data.y)
    a, b, c = map(lit, [data.c[0, 0], data.c[0, 1], data.c[1, 1]])
    text = f"""
-- F = D_M/D_H. The quadratic (F*U-V)^2-9 Var(F*U-V)
-- has positive coefficients when expanded at F=fcut.
def ca = ({h})^2-9*({a})
def cb = 9*({b})-({h})*({m})
def cc = ({m})^2-9*({c})
"""
    text += claim(
        "beyond", "ca>0 and ca*fcut+cb>0 and ca*fcut^2+2*cb*fcut+cc>0", "exact_rational"
    )
    text += claim("high_ex", "2*(exp(1.041*2.81/2)-1)/1.041 > fcut")
    text += claim(
        "high_ix",
        f"integral(t in range(0,{lit(Z)}), r_ix(t)/r_ix({lit(Z)})) > fcut",
        "certified_quadrature",
    )
    return text


def shape(data, k):
    p, w = DIRECTIONS[k]
    tag = "ex" if k == "exponential" else "ix"
    m = MODELS[k]
    t = np.array([70.0, p])
    mean = tree(f"({lit(a)})*({lit(b)})" for a, b in zip(w, data.y, strict=True))
    variance = tree(
        f"({lit(a)})*({lit(b)})*({lit(c)})"
        for a, row in zip(w, data.cov, strict=True)
        for b, c in zip(w, row, strict=True)
        if c
    )
    text = f"\ndef bound_{tag} = {mean} + sqrt(31.6571*{variance})\n"
    # Bound the signed projection and minus its derivative at every p'<=p.
    deriv, upper, proj = [], [], []
    integrals = {}
    u, d = m.evaluate(data.z, t)
    base = calc(data, u, d)
    for j, (a, role, x) in enumerate(zip(w, data.role, data.z, strict=True)):
        z = lit(x)
        wt = f"({lit(a)})"
        if role not in (DH, DM, DV):
            raise ValueError(role)
        mx = "1" if role == DH else z
        if a < 0:
            deriv.append(f"{wt}*{mx}*s_{tag}({z},{lit(p)})")
        else:
            upper.append(f"{wt}*{mx}")
            if role == DH:
                deriv.append(f"{wt}*r_{tag}({z})*s_{tag}({z},0)")
        if role == DH:
            endpoint = f"r_{tag}({z})"
        else:
            integrals[x] = d[j]
            left, right = bracket(d[j])
            endpoint = left if a > 0 else right
            if role == DV:
                if a > 0:
                    raise ValueError("expected upper limit")
                endpoint = bracket(base[j])[1]
                text += claim(
                    f"volume_{tag}", f"{z}*{right}^2*r_{tag}({z}) < {endpoint}^3"
                )
        proj.append(f"{wt}*{endpoint}")
    text += f"def projection_{tag} = {tree(proj)}\n"
    text += claim(
        "slope_" + tag, f"{tree(deriv)} > {tree(upper)}*s_{tag}(0.15,{lit(p)})"
    )
    if tag == "ix":
        z = 0.15
        r, h = m.evaluate([z], t)
        integrals[z] = h[0]
        vmax = bracket(np.cbrt(z * r[0] * h[0] * h[0]))[1]
        text += claim("mgs_volume", f"0.15*{bracket(h[0])[1]}^2*r_ix(0.15) < {vmax}^3")
        text += claim(
            "mgs_support",
            f"projection_ix>0 and projection_ix*0.96460*638.95 > bound_ix*148.69*{vmax}",
        )
    else:
        text += claim("free_scale", "projection_ex>0 and bound_ex<0")
    for x, center in sorted(integrals.items()):
        z = lit(x)
        fn = (
            f"integral(t in range(0,{z}),r_ix(t))"
            if tag == "ix"
            else f"(2*(1-r_ex({z}))/1.041)"
        )
        method = "certified_quadrature" if tag == "ix" else "interval_enclosure"
        for op, code, edge in zip(
            [">", "<"], ["lower", "upper"], bracket(center), strict=True
        ):
            text += claim(f"{code}_{tag}_{round(x * 1000)}", fn + op + edge, method)
    return text


def source(args):
    g = panels(args, Library(args.std).block("desi_dr2_bao"))["unified"]
    if (
        chi2.isf(TAIL, len(g.z)) >= 31.6571
        or min(x for x, _ in Domains(args).mgs) < 0.96460
    ):
        raise ValueError("measurement thresholds")
    return (
        HEADER
        + angular(next(variants(args)))
        + "".join(shape(g, k) for k in DIRECTIONS)
    )


if __name__ == "__main__":
    args = options(extra)
    proof(args, "high.plumb", source(args), "high_checks.csv")
