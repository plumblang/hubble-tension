"""Positive effective kinetic term throughout the continued interval by exact change of variable."""

from fractions import Fraction as F

from numpy.polynomial import Polynomial

from local_light import restricted
from local_refit import BENT, LAWS
from menu_summary import snapshot
from ratio_proof import claim
from releases import MODELS, options

# isort: split
from render import horner, literal, powers
from resolution import extra, on_cell, positive, proof

V_MIN = F(100, 381)
FIRST = """-- v=1/x, v in [100/381,1]. Keep the original u normalization.
-- E=1/(v^(p+1)*Q). The sign of the kinetic term for flat GR with
-- separately conserved matter d is the sign of 2 D - 3 d v^(2p-1) Q^3.
-- For d=0 this is just an increasing-rate test.
-- For p=2 upper bound v^3 by a line in v^2 on each [a,b].
-- The factored remainder is nonnegative on that interval.
-- Compare in a local Bernstein basis over the corresponding u interval.
"""


def compose(c, u):
    e = Polynomial([F(0)])
    for x in reversed(c):
        e = e * u + x
    return e


def cells(p, d, q, a=V_MIN, b=F(1), depth=0):
    if depth > 12:
        raise ValueError("no certificate")
    den = 1 - F(2, 7) ** p
    u0, u1 = (1 - a**p) / den, (1 - b**p) / den
    u = Polynomial([u0, u1 - u0])
    poly = compose(q, u)
    D = (p + 1) * poly - (p / den - p * u) * compose(
        [j * c for j, c in enumerate(q) if j], u
    )
    g = Polynomial([a ** (2 * p - 1), b ** (2 * p - 1) - a ** (2 * p - 1)])
    f = 2 * D - 3 * d * g * poly**3
    if not all(isinstance(x, F) for x in f.coef):
        raise ValueError("non-rational coefficient")
    if min(on_cell(list(f.coef), 0, 1)) > F(1, 10**7):
        yield a, b, u0, u1, list(f.coef)
    else:
        mid = (a + b) / 2
        yield from cells(p, d, q, a, mid, depth + 1)
        yield from cells(p, d, q, mid, b, depth + 1)


def case(law, s, k, t):
    m = MODELS[k]
    name = f"{law}_{s}_{k}"
    p = m.p
    if p not in (1, 2):
        raise ValueError("unsupported map")
    q = powers(m.coefficients(t))
    den = 1 - F(2, 7) ** p
    end = (1 - V_MIN**p) / den
    d = F(str(LAWS[law]))
    txt = f"""
def q_{name}(u) = {horner(q)}
def dq_{name}(u) = {horner([j * c for j, c in enumerate(q) if j])}
def inv_{name}(t) = q_{name}(t * {literal(end)})
def slope_{name}(u) = {p + 1} * q_{name}(u) - ({literal(p / den)} - {p}*u)*dq_{name}(u)
def kinetic_{name}(u,g) = 2 * slope_{name}(u) - {literal(3 * d)}*g*q_{name}(u)^3
"""
    txt += claim(
        "gradient_" + name,
        f"forall u in [0,2], deriv(u,q_{name}(u)) == dq_{name}(u)",
        "exact_symbolic",
    )
    for count in (1, 2, 4, 8, 16, 32):
        try:
            txt += positive("inv_" + name, [c * end**i for i, c in enumerate(q)], count)
            break
        except ValueError:
            continue
    else:
        raise ValueError("positive domain")

    start = V_MIN
    for j, (a, b, u0, u1, gap) in enumerate(cells(p, d, q)):
        if start != a or b <= a:
            raise ValueError("incomplete interval")
        start = b
        tag = f"{name}_{j}"
        txt += f"""
def arg_{tag}(t) = {literal(u0)} + ({literal(u1 - u0)}) * t
def chord_{tag}(t) = {literal(a ** (2 * p - 1))} + {literal(b ** (2 * p - 1) - a ** (2 * p - 1))} * t
def bound_{tag}(t) = kinetic_{name}(arg_{tag}(t),chord_{tag}(t))
def point_{tag}(v) = (v^{p}-{literal(a**p)}) / {literal(b**p - a**p)}
"""
        rhs = (
            "0"
            if p == 1
            else f"(v-{literal(a)})*({literal(b)}-v)*(v+{literal(a * b / (a + b))})"
        )
        txt += claim(
            "map_" + tag,
            f"""forall v in [0,1],
    arg_{tag}(point_{tag}(v)) == (1-v^{p}) / {literal(den)}
    and chord_{tag}(point_{tag}(v))-v^{2 * p - 1} == {rhs}""",
            "exact_symbolic",
        )
        txt += positive("bound_" + tag, gap, 1)
    if start != 1:
        raise ValueError("incomplete interval")
    return txt


def evidence(args):
    text = FIRST
    for fit, s, k, t, _ in snapshot(args):
        if fit == "continued" and k == BENT:
            # At z=0 the first two controls alone determine the slope.
            text += claim(
                "down_" + s, f"3 - 12*({literal(t[1])}-1)*98/45 < -21", "exact_rational"
            )
    for law, s, k, t, _ in restricted(args.out):
        text += case(law, s, k, t)
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "kinetic.plumb", evidence(a), "local_law.csv")
