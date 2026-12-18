"""Plumb source for ratio inversion and a constructive discrimination limit."""

from fractions import Fraction as F
from math import floor

import numpy as np

from direct import P95, Pair, samples
from joint import Bench, load_results
from releases import DH, DM, Library, options, pick
from witnesses import make

# isort: split
from audits import extra
from render import literal
from resolution import proof


def claim(name, statement, method="interval_enclosure"):
    return (
        f"claim {name}:\n    {statement}\n  expect conditional_result\n  by {method}\n"
    )


def ratios(args):
    text = """-- Positive H, one unknown ruler, effective-redshift sampling.
-- Raw coordinates and covariance in coordinates.csv. A Gaussian contrast at
-- fixed R has critical value q. The quadratic changes sign at both endpoints.
def qcrit = 3.841458820694124
def radial(h, ruler) = 299792.458 / (h*ruler)
"""
    text += claim(
        "one_ruler",
        "forall l in [1, 400], forall h in [1, 400], forall ruler in [1,500], radial(h, ruler) / radial(l, ruler) == l / h",
        "exact_symbolic",
    )
    for p in samples(args):
        if not isinstance(p, Pair):
            continue
        a, b = map(literal, p.y)
        v, w = map(literal, np.diag(p.c))
        for wide in [False, True]:
            l, h = p.bounds(P95, rho=-1.0 if wide else None)
            left, right = [floor(x * 10**7) / 10**7 for x in (l, h)]
            cov = "-sqrt(" + v + " * " + w + ")" if wide else literal(p.c[1, 0])
            k = p.name + ("_arbitrary" if wide else "")
            text += f"""
def low_{k} = {left:.7f}
def high_{k} = {right:.7f}
def f_{k}(r) = ({a} - {b}*r)^2 - qcrit*({v} + {w}*r^2 - 2*r*({cov}))
"""
            text += claim(
                "invert_" + k,
                f"""{b}^2 - qcrit*{w} > 0 and low_{k} > 0
    and f_{k}(low_{k}) > 0 and f_{k}(low_{k}+0.0000001) < 0
    and f_{k}(high_{k}) < 0 and f_{k}(high_{k}+0.0000001) > 0""",
            )
    text += """
-- Additional integrated slope condition, 0 <= d ln H/d ln(1+z) <= 2,
-- only across the two redshift offsets. Applies to the LRG2 / EQ2 pair.
def transport = ((1.7/1.706) * (2.49/2.5))^2
"""
    text += claim(
        "target_pair",
        """transport*low_dr2_narrow > 0.616381
    and high_dr2_narrow+0.0000001 < 0.715156
    and transport*low_dr2_narrow_arbitrary > 0.601439
    and high_dr2_narrow_arbitrary+0.0000001 < 0.732924""",
    )
    return text


def unit_solve(C, index):
    n = len(C)
    A = [[*row, F(i == index)] for i, row in enumerate(C)]
    for i in range(n):
        if A[i][i] <= 0:
            raise ValueError("clock covariance")
        A[i] = [v / A[i][i] for v in A[i]]
        for j in range(n):
            if i != j:
                A[j] = [v - A[j][i] * u for v, u in zip(A[j], A[i], strict=True)]
    return [row[-1] for row in A]


def precision(lib, index):
    c = [[F(x) for x in row] for row in lib.data("cc_moresco15_cov.json")["entries"]]
    cols = unit_solve(c, index)
    text = "\n-- Exact column of the inverse 15-clock covariance for the only changed rate.\n"
    for j, v in enumerate(cols):
        text += f"def weight_{j} = {literal(v)}\n"
    for i, row in enumerate(c):
        dot = " + ".join(f"{literal(v)}*weight_{j}" for j, v in enumerate(row))
        text += claim(
            f"solve_row_{i}", dot + " == " + str(int(i == index)), "exact_rational"
        )
    return text


def pulse(b):
    sample = "des_step"
    fits = load_results(b.args.out, sample, "expanded", b.panel(sample, "expanded"))
    ref = fits["lcdm"]
    wave = make(ref, fits["b4_05_12345"], 0.0)
    clocks = b.study.cc
    start, end = wave.intervals[1]
    ix = np.flatnonzero((clocks.z >= start) & (clocks.z <= end)).item()
    if clocks.z[ix] != 1.363 or b.sn["des"].z.max() >= start:
        raise ValueError("unexpected overlap")
    text = precision(Library(b.args.std), ix)
    text += f"""
-- Same H0, unknown ruler amplitude and all candle offsets in the two histories.
-- x=1+z, t=ln(x/2.5)/0.1. Outside [-1,1] set the bump identically zero.
def om = {literal(wave.omega)}
def rate_scale = {literal(ref.theta[0])}
def amplitude = {literal(ref.amp[0])}
def eta = {literal(wave.eps[1])}
def fbase(x) = 1-om+om*x^3
def coord(t) = 2.5 * exp(0.1*t)
def bump(t) = (1-t^2)^3
def fnew(t) = fbase(coord(t))*exp(-2*eta*bump(t))
def slow(x) = 1.5*om*x^3/fbase(x)
def slope(t) = slow(coord(t)) + 60*eta*t*(1-t^2)^2
def enthalpy(t) = 2*slope(t)*fnew(t)/3 - om*coord(t)^3
def radius = 96/(25*sqrt(5))
def initial = sqrt(fbase(1.7)/fbase(2.5))
def moved = initial*exp(eta)
"""
    text += claim(
        "support",
        f"""coord(-1) > 1+{literal(b.sn["des"].z.max())}
    and coord(-1) > 2.2620 and coord(1) < 2.763 and coord(1) < 2.8
    and initial > 0.6343778 and initial < 0.6343780
    and moved > 0.6521179 and moved < 0.6521180""",
    )
    text += claim(
        "smooth_join",
        """forall t in [-1,1], bump(-1) == 0 and bump(1) == 0
    and deriv(t, bump(t)) == -6*t*(1-t^2)^2
    and deriv(t, deriv(t,bump(t))) == -6*(1-t^2)*(1-5*t^2)""",
        "exact_symbolic",
    )
    text += claim(
        "base_monotone",
        """forall x in [1,3.5],
    deriv(x, slow(x)) == 4.5*om*(1-om)*x^2/fbase(x)^2""",
        "exact_symbolic",
    )
    text += claim(
        "pulse_slope",
        """slow(coord(-1)) > 1 and slow(coord(1)) < 1.36
    and 10*eta*radius < 0.474 and slow(3.5)<2 and slow(1)>0""",
    )
    text += claim(
        "stress_energy",
        """1-om - (1-exp(-2*eta))*fbase(coord(1)) > 0.3
    and enthalpy(0) < -0.2 and enthalpy(0.5) > 0.2""",
    )
    text += """
-- The change in D_M/r_d is an integral in t. x / sqrt(fbase(x))
-- decreases on this support, exp(eta*u)-1 <= (exp(eta)-1)*u by convexity.
def primitive(t) = t - t^3 + 3*t^5/5 - t^7/7 + 16/35
def arg(x) = 10*ln(x/2.5)
def shift(t) = amplitude * 0.1 * (exp(eta)-1) * coord(-1)/sqrt(fbase(coord(-1))) * primitive(t)
def delta_h(x) = amplitude / sqrt(fbase(x)) * (exp(eta*bump(arg(x)))-1)
"""
    text += claim(
        "primitive_check",
        """forall t in [-1,1], deriv(t, primitive(t)) == bump(t)
    and primitive(-1) == 0 and primitive(1) == 32/35""",
        "exact_symbolic",
    )
    text += claim(
        "transverse_inputs",
        """arg(2.299)>-1 and arg(2.49)<1 and arg(2.363)>-1
    and arg(2.363)<1 and arg(2.828)>1 and arg(3.33)>1
    and shift(arg(2.299)) > 0 and delta_h(2.299)>0 and delta_h(2.49)>0""",
    )
    text += f"""def changed_clock = rate_scale*sqrt(fbase(2.363))*(exp(-eta*bump(arg(2.363)))-1)
def clock_loss = weight_{ix} * changed_clock^2
"""
    g = b.blocks["expanded"]
    zs = np.unique(g.z[g.z >= start])
    if (
        not np.array_equal(zs, [1.299, 1.49, 1.828, 2.33])
        or (g.cov[np.not_equal.outer(g.z, g.z)] != 0).any()
    ):
        raise ValueError("changed geometry block")
    for i, z in enumerate(zs):
        c = pick(g, (z, DM), (z, DH)).cov
        a, h = map(literal, np.diag(c))
        r = literal(c[0, 1])
        val = literal(1 + z)
        mm = f"shift(arg({val}))" if z < end else "shift(1)"
        hh = f"delta_h({val})" if z < end else "0"
        if z < end and c[0, 1] > 0:
            raise ValueError("cross term could decrease")
        text += f"""def max_m_{i} = {mm}
def ch_{i} = {hh}
def cap_{i} = ({h}*max_m_{i}^2 + {a}*ch_{i}^2 - 2*({r})*ch_{i}*max_m_{i}) / ({a}*{h} - ({r})^2)
"""
    text += """def dmax = clock_loss + cap_0 + cap_1 + cap_2 + cap_3
def half = sqrt(1.36)/2
"""
    text += claim("mean_distance_bound", "clock_loss < 0.00157 and dmax < 1.36")
    text += claim(
        "conditional_error_floor",
        """0.5 - (half - half^3/6 + half^5/40)/sqrt(2*3.14159) > 0.279""",
    )
    return text


def blind():
    text = """
-- A second construction. No bound on d ln H/d ln x. Half-width in z.
-- r_new = r_base + a * (x/2.5) * P(t) on [-1,1] and unchanged outside.
def width = 0.0002
def xx(t) = 2.5 + width*t
def wave(t) = (1-t^2)^3*(1-27*t^2+66*t^4)
def slope_wave(t) = -60*t+600*t^3-1680*t^5+1800*t^7-660*t^9
def curvature_wave(t) = -60+1800*t^2-8400*t^4+12600*t^6-5940*t^8
def area0(t) = t - 10*t^3 + 30*t^5 - 40*t^7 + 25*t^9 - 6*t^11
def area1(t) = (t^2 - 15*t^4 + 50*t^6 - 70*t^8 + 45*t^10 - 11*t^12)/2
def extra = (moved-initial) / sqrt(fbase(1.7))
def rr(t) = 1/sqrt(fbase(xx(t))) + extra*(xx(t)/2.5)*wave(t)
def drdx(t) = -slow(xx(t))/(xx(t)*sqrt(fbase(xx(t))))
    + extra/2.5*(wave(t)+xx(t)/width*slope_wave(t))
"""
    text += claim(
        "wave_derivatives",
        """forall t in [-1,1],
    deriv(t,wave(t)) == slope_wave(t)
    and deriv(t,slope_wave(t)) == curvature_wave(t)
    and deriv(t,area0(t)) == wave(t)
    and deriv(t,area1(t)) == t*wave(t)""",
        "exact_symbolic",
    )
    text += claim(
        "wave_joins",
        """wave(-1) == 0 and wave(1) == 0
    and slope_wave(-1) == 0 and slope_wave(1) == 0
    and curvature_wave(-1) == 0 and curvature_wave(1) == 0
    and wave(0) == 1 and area0(-1) == 0 and area0(0) == 0 and area0(1) == 0
    and area1(-1) == 0 and area1(0) == 0 and area1(1) == 0""",
        "exact_rational",
    )
    text += claim("wave_positive", "forall t in [-1,1], rr(t)>0")
    text += claim(
        "wave_rate",
        """rr(0)*sqrt(fbase(1.7)) > 0.6521179
    and rr(0)*sqrt(fbase(1.7)) < 0.6521180
    and drdx(-0.2) > 400 and drdx(0.2) < -400""",
    )
    text += """
-- F=D_M/D_H in flat geometry. With slope s its derivative is 1+sF/x.
def rising(x,a) = a*x^2-x
def linear(x,b) = x+b
"""
    text += claim(
        "shape_arcs",
        """forall x in [1,3.5], forall a in [0,10], forall b in [-10,10],
    deriv(x,rising(x,a)) == 1+2*rising(x,a)/x
    and deriv(x,linear(x,b)) == 1""",
        "exact_symbolic",
    )
    return text


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")


def run(args):
    text = ratios(args) + pulse(Bench(args)) + blind()
    proof(args, "bounds.plumb", text, "bounds.csv")


if __name__ == "__main__":
    run(options(flags))
