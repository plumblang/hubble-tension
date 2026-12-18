"""Sharp elapsed-time envelopes over a whole continuous slope class with marginal bands."""

from dataclasses import dataclass

import numpy as np
from scipy.stats import norm

from continuation import radial
from joint import Bench
from local_summary import candidates
from releases import MODELS, options, write
from time_projection import AGES, FOCUS, select

# isort: split
from observations import K
from physics import rates


@dataclass
class Box:
    z: np.ndarray
    lo: np.ndarray
    hi: np.ndarray
    ruler: np.ndarray
    slope: float

    def scaled(self, width):
        lo, hi = self.lo.copy(), self.hi.copy()
        lo[self.ruler] *= width
        hi[self.ruler] *= width
        return lo, hi

    def bounds(self):
        # For h=1/H every lower reading at i implies h_j >= lo_i * A_ij.
        # At ruler nodes both bounds carry an extra factor 1/B.
        x = 1 + self.z
        A = np.minimum(x[:, None] / x, 1.0) ** self.slope
        a, b = self.lo[:, None] * A, self.hi[None, :]
        u = self.ruler[:, None]
        if np.any((u == self.ruler) & (a > b)):
            return None
        if np.all(u) or not np.any(u):
            return (1.0, 1.0)
        xlo = np.max((a / b)[~u & self.ruler])
        xhi = 1 / np.max((a / b)[u & ~self.ruler])
        return (xlo, xhi) if xlo <= xhi else None

    def extremal(self, scale, sign, nodes):
        v, w = self.scaled(scale)
        ratio = (1 + self.z[:, None]) / (1 + nodes)
        if sign == -1:
            return np.max(v[:, None] * np.minimum(ratio, 1) ** self.slope, axis=0)
        return np.min(w[:, None] * np.maximum(ratio, 1) ** self.slope, axis=0)

    def curve(self, age, scale, sign):
        nodes = np.unique(np.r_[age, self.z])
        h = self.extremal(scale, sign, nodes)
        l, u = self.scaled(scale)
        read = h[np.searchsorted(nodes, self.z)]
        if np.any(read < l - 1e-13) or np.any(read > u + 1e-13):
            raise ValueError("bad support")
        logstep = np.diff(np.log1p(nodes))
        logfall = -np.diff(np.log(h))
        if min(logfall) < -1.0e-12 or min(self.slope * logstep - logfall) < -1.0e-12:
            raise ValueError("slope")
        # Between observations, the lower envelope is first maximally
        # decreasing then constant. The upper puts these in reverse order.
        flat = logstep - logfall / self.slope
        edge = h[1:] if sign == -1 else h[:-1]
        integral = (h[:-1] - h[1:]) / self.slope + edge * flat
        use = (nodes[:-1] >= age[0]) & (nodes[1:] <= age[1])
        return sum(integral[use]), nodes, h


def box(cc, g, n, slope):
    z, low, high, ruler = [], [], [], []
    for r, data in [(False, cc), (True, g)]:
        if data is None:
            continue
        err = n * np.sqrt(np.diag(data.cov))
        lo, hi = np.maximum(0, data.y - err), data.y + err
        if not r:
            lo, hi = (
                1 / hi,
                np.divide(1, lo, out=np.full_like(lo, np.inf), where=(lo > 0)),
            )
        z.extend(data.z)
        low.extend(lo)
        high.extend(hi)
        ruler.extend([r] * len(lo))
    return Box(np.array(z), np.array(low), np.array(high), np.array(ruler), slope)


def intervals(b):
    rows, detail = [], []

    def systems():
        yield "bc03", "clocks", b.study.cc, None
        for name, g in select(b):
            yield name, "radial", None, g
            yield name, "both", b.study.cc, g

    for name, group, c, g in systems():
        count = (0 if c is None else len(c.z)) + (0 if g is None else len(g.z))
        for slope in [1.5, 2, 3] if name in ("bc03", FOCUS) else [2]:
            for cut, n in [
                ("centres", 0),
                ("one", 1),
                ("two", 2),
                ("joint95", norm.isf(0.025 / count)),
            ]:
                reg = box(c, g, n, slope)
                bounds = reg.bounds()
                for label, age in AGES.items():
                    key = [name, group, slope, cut, label]
                    unit = "c_dt_over_rd" if c is None else "Gyr"
                    if bounds is None:
                        rows.append([*key, n, unit, "incompatible", "", "", "", ""])
                        continue
                    ends = []
                    for sign, scale in zip([-1, 1], bounds, strict=True):
                        t, z, h = reg.curve(age, scale, sign)
                        ends.append(t if c is None else K * t)
                        if name in (FOCUS, "bc03") and slope == 2:
                            detail.extend(
                                [*key, sign, zz, hh]
                                for zz, hh in zip(z, h, strict=True)
                            )
                    B = ["", ""] if group != "both" else [1 / bounds[1], 1 / bounds[0]]
                    rows.append([*key, n, unit, "attained", *B, *ends])
    write(
        b.args.out / "time_range.csv",
        "panel group slope errors age width unit status B_min B_max lower upper",
        rows,
    )
    write(
        b.args.out / "time_witness.csv",
        "panel group slope errors age sign z inverse_or_scaled",
        detail,
    )


def elapsed(m, t, lo, hi, n=64):
    x, w = np.polynomial.legendre.leggauss(n)
    z = (hi + lo + (hi - lo) * x) / 2
    return K * (hi - lo) / (2 * t[0]) * (w @ (radial(m, t, z) / (1 + z)))


def run(b):
    intervals(b)
    rows = []
    z = np.linspace(0.0, 2.81, 2811)
    for law, s, k, t, A in candidates(b.args):
        m = MODELS[k]
        y = rates(m, t, z)
        slope = 1.5 * y[:, 1] / y[:, 0]
        p, q = [elapsed(m, t, *v) for v in AGES.values()]
        if (
            max(
                abs(a - m.elapsed(t, *v))
                for a, v in zip((p, q), AGES.values(), strict=True)
            )
            > 2e-8
        ):
            raise ValueError("elapsed integral")
        rows.append(
            [
                law,
                s,
                k,
                min(slope),
                max(slope),
                int(min(slope) >= 0 and max(slope) <= 2),
                p,
                q,
                p / q,
                A * t[0] * p / K,
                A * t[0] * q / K,
            ]
        )
    write(
        b.args.out / "time_shapes.csv",
        "law sample model slope_min slope_max slope_grid high_Gyr low_Gyr ratio W_high W_low",
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
