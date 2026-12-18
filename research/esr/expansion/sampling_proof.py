"""Certify the monotone envelopes and six continuous adjoint bounds in Plumb."""

from math import ceil

from observations import options
from render import literal
from resolution import extra, proof
from sampling import BASES, L, H, P, R, MID, U, V, MODES, certificate, selected
from sampling_caps import search


def signatures():
    rows = []
    for (mode, sign), sets in BASES.items():
        for indices in sets:
            _, d, _ = certificate(mode, sign, indices)
            cut = d[2] if mode == "point" else 0
            win = d[2] if mode == "window" else 0
            row = (sign, d[0] + 1e-11, 0 if abs(d[1]) < 1e-14 else d[1], cut, win)
            tag = "k" + "".join(map(str, indices))
            rows.append("  | " + tag + " => " + ", ".join(map(literal, row)))
    return (
        """import std.math.quadrature (gauss_legendre_8)

-- x = 1+z. A point rate and the two-bin operator are alternative inputs.
-- The signed target is bounded above by a combination of the moments.
-- Raise each intercept by 1e-11 to enclose numerical rounding.
table envelopes(sgn,offset,slope,point,window)
"""
        + "\n".join(rows)
        + """
table pieces(x,y,left,target,window)
  | b0 => 2.484, 2.8, 1, 0, 0
  | b1 => 2.8, 2.825312159, 1, 1, 0
  | b2 => 2.825312159, 2.965, 1, 1, 1
  | b3 => 2.965, 3.068688133, 0, 1, 1
  | b4 => 3.068688133, 3.2, 0, 1, 0
  | b5 => 3.2, 3.33, 0, 0, 0
def span(x,l,h) = ln(max(l,min(h,x))/l)
def slack(i,j,x) = envelopes[i]["offset"] + envelopes[i]["slope"]*(x-2.484)
    + envelopes[i]["point"]*pieces[j]["left"]
    + envelopes[i]["window"]*span(x,2.825312159,3.068688133)
    - envelopes[i]["sgn"]*span(x,2.8,3.2)
def signed_slope(i,j,x) = envelopes[i]["slope"]*x
    + envelopes[i]["window"]*pieces[j]["window"] - envelopes[i]["sgn"]*pieces[j]["target"]
claim no_interior_minimum:
    sum(i in range(0,9),sum(j in range(0,6),min(0,
      signed_slope(i,j,pieces[j]["x"])*signed_slope(i,j,pieces[j]["y"])))) == 0
  expect conditional_result
  by exact_rational
claim majorants:
    sum(i in range(0,9),sum(j in range(0,6),
      min(0,slack(i,j,pieces[j]["x"])-1e-12) + min(0,slack(i,j,pieces[j]["y"])-1e-12))) > -1e-13
  expect conditional_result
  by interval_enclosure

-- q=H0/H. Conditional interpolation for 0 <= d ln H/d ln x <= 2.
-- On a segment let V'=e V/x - alpha - beta/x. Check its two primitives.
def flat(x,y,t,a,b) = t+a*(y-x)+b*ln(y/x)
def falling(x,y,t,a,b) = (x/y)^2*t+a*(x-x^2/y)+b*(1-(x/y)^2)/2
claim primitives: forall x in [2,4], forall y in [2,4], forall t in [-1,1],
    forall a in [-3,3], forall b in [-3,3],
    deriv(x,flat(x,y,t,a,b)) == -a-b/x
    and deriv(x,falling(x,y,t,a,b)) == 2*falling(x,y,t,a,b)/x-a-b/x
  expect conditional_result
  by exact_symbolic
def recurrence(x,y,t,a,b,f) = (1-f)*flat(x,y,t,a,b)+f*falling(x,y,t,a,b)
def wrong_sign(f,v) = max(0,(2*f-1)*v)
def turn(x,y,a,b) = min(max(0,max(a+b/x,a+b/y)),max(0,max(-a-b/x,-a-b/y)))
def anchor(x) = 1/sqrt(1+0.3062729092*(x^3-1))
def length = 1000 * (1/(68.32119845*(1 km/s/Mpc)))/(1 Gyr)
def node(l,h,i,t) = l + (h-l)*(2*i+1+t)/20
def area(l,h,k) = (h-l)/20 * sum(i in range(0,10),sum(w in gauss_legendre_8,
    w["weight"]*anchor(node(l,h,i,w["node"]))/node(l,h,i,w["node"])^k))
def fixed_area = area(2.484,3.33,0)
def fixed_time = area(2.825312159,3.068688133,1)
claim quadrature_margin:
    1.18^3-1 < 0.65 and 0.846/20 < 0.095*0.18*2.484
    and 4*0.095^16/(1-0.095)+1e-20 < 1e-13
  expect conditional_result
  by exact_rational
-- The continuous argument and the treatment of decimal endpoints
-- are in the report. A 1e-9 allowance dominates their accumulated error.
claim margin: 12*3e-12 + 2*3.33^2*3e-12 + 6*1e-13 < 1e-9
  expect conditional_result
  by exact_rational
"""
    )


def bound_text(section, mode, sign):
    result = search(section, 2, mode, sign)
    tag = mode + ("_lo" if sign < 0 else "_hi")
    last = len(result.path) - 1
    if last >= 12:
        raise ValueError("too many pieces")
    z = result.price
    point = z[3] if mode == "point" else 0
    window = z[3] if mode == "window" else 0
    limit = ceil((sign * result.outer + 0.00003) * 100) / 100
    rows = []
    for i, (x, y, e, a, b, start, end) in enumerate(result.path):
        if any(x < t < y for t in (L, P, U, MID, V, R, H)):
            raise ValueError("unpartitioned weight")
        vals = (
            x,
            y,
            int(e == 2),
            start,
            end,
            int(x >= P and y <= R),
            int(x >= U and y <= V),
            int(y == MID),
        )
        rows.append(f"  | c{i} => " + ", ".join(map(literal, vals)))
    return (
        f"""
-- {mode}, sign {sign}. steep=1 means e=2.
table {tag}(x,y,steep,v,t,goal,win,atpoint)
"""
        + "\n".join(rows)
        + f"""
def const_{tag} = -({literal(z[2])})
def point_{tag} = {literal(point)}
def window_{tag} = {literal(window)}
def beta_{tag}(i) = ({sign})*{tag}[i]["goal"] - window_{tag}*{tag}[i]["win"]
claim partition_{tag}:
    {tag}[0]["x"] == 2.484 and {tag}[{last}]["y"] == 3.33
    and sum(i in range(0,{last}),abs({tag}[i]["y"]-{tag}[i+1]["x"])) == 0
    and sum(r in {tag}, min(0,r["y"]-r["x"])
       - abs(r["steep"]*(1-r["steep"]))
       - abs(r["goal"]*(r["y"]-r["x"])-max(0,min(3.2,r["y"])-max(2.8,r["x"])))
       - abs(r["win"]*(r["y"]-r["x"])-max(0,min(3.068688133,r["y"])-max(2.825312159,r["x"])))
       - abs(r["atpoint"]*(r["y"]-2.965))) == 0
    and sum(r in {tag},r["atpoint"]) == 1
  expect conditional_result
  by exact_rational
claim adjoint_{tag}:
    sum(i in range(0,{last + 1}),
      abs({tag}[i]["v"]-recurrence({tag}[i]["x"],{tag}[i]["y"],{tag}[i]["t"],
          const_{tag},beta_{tag}(i),{tag}[i]["steep"]))
      + turn({tag}[i]["x"],{tag}[i]["y"],const_{tag},beta_{tag}(i))
      + wrong_sign({tag}[i]["steep"],{tag}[i]["v"])
      + wrong_sign({tag}[i]["steep"],{tag}[i]["t"]))
    + sum(i in range(0,{last}),abs({tag}[i]["t"]-{tag}[i+1]["v"]+point_{tag}*{tag}[i]["atpoint"])) < 1e-12
  expect conditional_result
  by interval_enclosure
claim limit_{tag}:
    abs(const_{tag})+abs(window_{tag}) < 6
    and length*({tag}[0]["v"]*anchor(2.484) - {tag}[{last}]["t"]*anchor(3.33)
      - const_{tag}*fixed_area + point_{tag}*anchor(2.965) + window_{tag}*fixed_time + 1e-9)
      < {literal(limit)}
  expect conditional_result
  by interval_enclosure
"""
    )


def content(out):
    s = next(
        q for panel, model, q in selected(out) if panel == "des" and model == "lcdm"
    )
    return signatures() + "".join(
        bound_text(s, mode, sign) for mode in MODES for sign in (-1, 1)
    )


if __name__ == "__main__":
    args = options(extra)
    proof(args, "support.plumb", content(args.out), "sampling_proof.csv")
