"""Validate the polynomial signs and enclose the three alternating age differences."""

from fractions import Fraction as F
from math import ceil

from age_shape import read, parameters, proxy
from observations import options
from render import literal
from resolution import extra, proof

HEADER = """import std.math.quadrature (gauss_legendre_8)

-- F = (H/H0)^2, x=1+z, q=H0/H0_null. Compare the integrands for
-- elapsed time. The first, middle and last interval have signs +,-,+.
def hub(x,m,b) = 1 + m*(x^3-1) + b*(x-1)/x
def cleared(x,m,b) = x + m*x*(x^3-1) + b*(x-1)
def positive_part(x,u,v) = x^2 + (u+v)*x + u^2 + u*v + v^2
claim positive: forall x in [1,3.5], forall u in [1,3.5], forall v in [1,3.5],
    positive_part(x,u,v) > 0
  expect conditional_result
  by interval_enclosure

-- Difference of squared cross-products for two flat dust+vacuum
-- time slopes is affine in x^3. It cannot change sign twice.
def line(s,t,m,n,y) = s^2*(1+n*(y-1)) - t^2*(1+m*(y-1))
claim at_most_one_crossing: forall s in [0,50], forall t in [0,50],
    forall m in [0,1], forall n in [0,1], forall w in [0,1],
    forall a in [1,43], forall c in [1,43],
    line(s,t,m,n,(1-w)*a + w*c)
    == (1-w)*line(s,t,m,n,a) + w*line(s,t,m,n,c)
  expect conditional_result
  by exact_symbolic
claim common_zero: forall x in [-50000,50000], forall y in [-50000,50000],
    forall c in [-50000,50000], (y+c)-(x+c) == y-x
  expect conditional_result
  by exact_symbolic

-- On radius 0.18*x around a real centre x, bound the fractional
-- variation of F, then use the Taylor tail and the monomial
-- moment errors of the positive GL8 rule. See README for the argument.
def ratio = 5/32
def variation = 1.18^3 - 1 + 0.24*0.18/0.82
def tail = 3 * ratio^16 / (1-ratio)
def quadrature_error = 2*16000*2.5*(2*tail + 3e-28)
claim tail_arithmetic: variation < 0.70 and 9*0.82^2*0.30 > 1
    and 0.056/2 < ratio*0.18 and quadrature_error < 1e-7
  expect conditional_result
  by interval_enclosure
def factor(h) = 1000 * (1 / (h * (1 km/s/Mpc))) / 1 Gyr
def difference(x,m,b,n,p) = (1/sqrt(hub(x,m,b))-sqrt(p/hub(x,n,0)))/x
"""


def content(out):
    parts = [HEADER]
    for row in read(out, "age_envelopes"):
        key, region = row["panel"], row["region"]
        tag = key + "_" + region
        h, m, b, _ = parameters(out, key)
        points = [1 + F(row[k]) for k in ("start", "z1", "z2", "end")]
        a, u, v, d = points
        n, p = proxy(m, b, u - 1, v - 1)
        scale = n - p * m
        values = {"h": h, "m": m, "b": b, "n": n, "p": p, "u": u, "v": v}
        parts.extend(f"def {k}_{tag} = {literal(z)}" for k, z in values.items())
        parts.append(f"""claim ordered_{tag}:
    {literal(a)} < u_{tag} and u_{tag} < v_{tag} and v_{tag} < {literal(d)}
    and n_{tag} > 0.01 and n_{tag} < 0.95
    and m_{tag} > 0.01 and m_{tag} < 0.95
    and b_{tag} > 0 and b_{tag} < 0.24
    and {literal(scale)} > 0 and p_{tag} > 0 and p_{tag} < 1
    and factor(h_{tag}) < 16000
    and h_{tag}/sqrt(p_{tag}) > 40 and h_{tag}/sqrt(p_{tag}) < 110
  expect conditional_result
  by interval_enclosure
claim crossings_{tag}: forall x in [1,3.5],
    cleared(x,n_{tag},0) - p_{tag} * cleared(x,m_{tag},b_{tag})
    == {literal(scale)} * (x-u_{tag}) * (x-v_{tag}) * positive_part(x,u_{tag},v_{tag})
  expect conditional_result
  by exact_symbolic""")
        target = F(row["r1"])
        for i, (lo, hi) in enumerate(zip(points[:-1], points[1:], strict=True)):
            width = hi - lo
            cells = ceil(width / (lo * F(56, 1000)))
            step = width / (2 * cells)
            parts.append(f"""def time_{tag}_{i} = factor(h_{tag}) * {literal(step)}
    * sum(i in range(0,{cells}), sum(w in gauss_legendre_8,
        w["weight"] * difference({literal(lo)} + {literal(step)}*(2*i+1+w["node"]),
            m_{tag},b_{tag},n_{tag},p_{tag})))
claim alternating_{tag}_{i}:
    {literal(step)} <= 0.028 * {literal(lo)}
    and abs(time_{tag}_{i} - ({literal(target * (-1) ** i)})) < 4e-7
  expect conditional_result
  by interval_enclosure""")
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    args = options(extra)
    proof(args, "ages.plumb", content(args.out), "age_proof.csv")
