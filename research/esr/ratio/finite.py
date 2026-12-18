"""How well can finite radial windows determine a rate at a point?"""

import csv
from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from direct import P95, Pair
from releases import DH, Library, options, pick, unified, write

N = 16384
LENGTHS = (0, 1.125, 2, 10, 16, 17, 19, 20, 50, 194, 195, 353, 354)
TARGETS = ("lcdm", "b4_05_12345")


def fid(x):
    return np.sqrt(0.315 * x**3 + 0.685)


def log_rate(t, slope, bend):
    # Integral from 0 to t of clip(slope + bend*v, 0, 2).
    if bend == 0:
        return slope * t
    y = slope + bend * t
    return np.where(
        y < 0,
        -(slope**2) / (2 * bend),
        np.where(y > 2, 2 * t - (2 - slope) ** 2 / (2 * bend), t * (slope + y) / 2),
    )


@dataclass
class Bin:
    tag: str
    start: float
    target: float
    stop: float
    mean: float
    observed: float
    t: np.ndarray
    weights: np.ndarray
    z: np.ndarray
    raw: np.ndarray

    def limits(self, omega):
        x, y, m, u = 1 + np.array([self.start, self.stop, self.mean, self.target])

        def g(x):
            return np.sqrt((omega * x**3 + 1 - omega) / (omega * m**3 + 1 - omega))

        l, r = g(x), g(y) * (u / y) ** 2
        slope = (r - l) / (y - x)
        h = omega * m**3 + 1 - omega
        dl = 1.5 * omega * x**2 / (g(x) * h)
        dr = -(omega / 2 + 2 * (1 - omega) / y**3) * u**2 / (g(y) * h)
        if not dl > slope > dr:
            raise ValueError("endpoint chord is not the lower envelope")
        q = (y - m) / (y - x)
        return [q * l + (1 - q) * r, q * l * (u / x) ** 2 + (1 - q) * g(y)], [
            dl,
            slope,
            dr,
        ]

    def unbounded_bend(self):
        s = np.exp(-2 * self.t)
        return [self.weights @ np.minimum(1, s), self.weights @ np.maximum(1, s)]

    def factor(self, slope, bend):
        return np.exp(-log_rate(self.t, slope, bend)) @ self.weights

    def bounded(self, L, steps=N):
        # At fixed central slope, clipping the fastest permissible change
        # on either side extremizes every integrand simultaneously.
        b = np.linspace(0, 2, steps + 1)
        curv = self.t**2 + (1 / L if L else 0)
        error = (
            self.weights
            @ (np.maximum(1, np.exp(-2 * self.t)) * curv)
            * (2 / steps) ** 2
            / 8
        )
        low, high = self.factor(b[:, None], L), self.factor(b[:, None], -L)
        i, j = np.argmin(low), np.argmax(high)
        return [low[i], high[j]], [b[i], b[j]], error


def bins(args):
    with (args.out / "weights.csv").open() as src:
        data = list(csv.DictReader(src))
    g = Library(args.std).block("desi_dr2_bao")
    b = unified(args)["narrow"]
    low = pick(g, (0.706, DH))
    high = pick(b, (1.49, DH))
    p = high.with_block(low)
    pair = Pair("dr2_narrow", (0.706, 1.49), p.y, p.cov, "between_bins_zero")
    out = []
    for tag, u, x, y, m, obs in [
        ("LRG2", 0.7, 0.6, 0.8, 0.706, low.y[0]),
        ("EQ2", 1.5, 1.4, 1.6, 1.49, high.y[0]),
    ]:
        z, w = np.array(
            [(r["z"], r["matched"]) for r in data if r["tracer"] == tag], float
        ).T
        if (
            len(z) != 20
            or not x < z.min() < z.max() < y
            or min(w) <= 0
            or abs(sum(w) - 1) > 1e-9
            or abs(z @ w - m) > 1e-9
        ):
            raise ValueError("window")
        w = w / w.sum()
        t = np.log((1 + z) / (1 + u))
        out.append(Bin(tag, x, u, y, m, obs, t, w * fid(1 + z) / fid(1 + m), z, w))
    return pair, out


def targets(args):
    for fit, name in [("original", "window"), ("expanded", "fits/expanded_des_step")]:
        with (args.out / (name + ".csv")).open() as f:
            table = list(csv.DictReader(f))
        for k in TARGETS:
            if fit == "original":
                (r,) = [
                    v
                    for v in table
                    if v["model"] == k
                    and v["high"] == "EQ2"
                    and v["panel"] == "des_step"
                ]
                yield fit, k, float(r["R_target"])
            else:
                (r,) = [v for v in table if v["model"] == k]
                yield fit, k, float(r["R"])


def point_interval(pair, factors):
    a, b = np.asarray(factors)
    return pair.value * a / b[::-1]


def match(win, target, beta, L):
    a, b = win
    sl, sh = beta

    def point(y):
        return (b.observed / b.factor(sh, -y)) / (a.observed / a.factor(sl, y))

    bend = brentq(lambda x: point(x) - target, 0, L)
    u = a.observed / a.factor(sl, bend)
    v = b.observed / b.factor(sh, -bend)
    # Two linear ramps, each one eighth of the intervening logarithmic width,
    # joined by a constant log slope. The integral fixes the plateau exactly.
    left, right = (
        np.log((1 + a.stop) / (1 + a.target)),
        np.log((1 + b.start) / (1 + b.target)),
    )
    us, vs = (
        u * np.exp(-log_rate(left, sl, bend)),
        v * np.exp(-log_rate(right, sh, -bend)),
    )
    pre, post = np.clip([sl + bend * left, sh - bend * right], 0, 2)
    gap = np.log((1 + b.start) / (1 + a.stop))
    mid = (np.log(us / vs) / gap - (pre + post) / 16) * 8 / 7
    if not (0 <= mid <= 2 and abs(v / u - target) < 1e-12 and 0 <= bend <= L):
        raise ValueError("gap")
    return [bend, sl, sh, u, v, us, vs, pre, mid, post, point(bend)]


def run(args):
    pair, win = bins(args)
    intervals, weights, joins = [], [], []

    def line(name, L, factors):
        lo, hi = point_interval(pair, factors)
        rel = np.array([lo, hi]) / pair.value
        intervals.append(
            [
                name,
                L,
                *np.ravel(factors),
                lo,
                hi,
                *(rel * pair.bounds(P95)),
                *(rel * pair.bounds(P95, -1)),
            ]
        )

    for omega in (0, 0.315):
        vals = []
        for w in win:
            limits, deriv = w.limits(omega)
            weights.append([w.tag, omega, *limits, *deriv])
            vals.append(limits)
        line("mean", omega, vals)
    line("matched", "unlimited", [w.unbounded_bend() for w in win])
    searches = {}
    factors = []
    for L in LENGTHS:
        inner, outer, best = [], [], []
        for w in win:
            val, slope, err = w.bounded(L)
            inner.append(val)
            outer.append([val[0] - err, val[1] + err])
            best.append(slope)
            factors.append([w.tag, L, *val, *slope, err])
        line("matched", L, outer)
        searches[L] = (
            point_interval(pair, inner)[0],
            point_interval(pair, outer)[0],
            [best[0][0], best[1][1]],
        )
    for fit, k, r in targets(args):
        below = max(L for L, (lo, b, _) in searches.items() if b > r)
        above = min(L for L, (lo, b, _) in searches.items() if lo < r)
        if below >= above:
            raise ValueError("threshold")
        joins.append(
            [fit, k, r, below, above, *match(win, r, searches[above][2], above)]
        )
    write(
        args.out / "finite_bins.csv",
        "rule omega_or_L low_min low_max high_min high_max R_min R_max lo95 hi95 worst_lo95 worst_hi95",
        intervals,
    )
    write(
        args.out / "finite_mean.csv",
        "bin omega lower upper derivative_left chord derivative_right",
        weights,
    )
    write(
        args.out / "finite_slope.csv",
        "bin L lower upper s_lower s_upper interpolation_error",
        factors,
    )
    write(
        args.out / "finite_witness.csv",
        "fit target R insufficient_L sufficient_L bend s_low s_high U_low U_high U_a U_b s_a s_middle s_b matched_R",
        [[*r[:2], *[format(x, ".17g") for x in r[2:]]] for r in joins],
    )


if __name__ == "__main__":
    run(options())
