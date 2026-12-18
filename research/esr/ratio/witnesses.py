"""Constructive distinguishability checks at fixed scales, calibration and covariance."""

import itertools
from dataclasses import dataclass
from functools import cache

import numpy as np
from scipy.stats import norm

from geometry import calc
from joint import MAIN, PAIR_Z, Bench, load_results, ratio
from releases import TARGET, options, write

MAG = 5 / np.log(10)


@cache
def rule(n):
    return np.polynomial.legendre.leggauss(n)


@dataclass
class Change:
    omega: float
    base: float
    wanted: float
    share: float
    widths: tuple = (0.032, 0.10)

    @property
    def eps(self):
        return np.log(self.wanted / self.base) * np.array([-self.share, 1 - self.share])

    @property
    def intervals(self):
        u = np.log1p(TARGET)
        d = np.array(self.widths)
        return np.expm1(np.column_stack([u - d, u + d]))

    def at(self, z):
        x = 1 + np.asarray(z)
        t = (np.log(x)[..., None] - np.log1p(TARGET)) / self.widths
        bump = np.maximum(1 - t * t, 0.0)
        F = 1 + self.omega * (x**3 - 1)
        r = np.exp((bump**3) @ self.eps) / np.sqrt(F)
        slope = 1.5 * self.omega * x**3 / F + (6 * t * bump**2) @ (
            self.eps / self.widths
        )
        return r, slope

    def slopes(self):
        _, s = self.at(self.intervals)
        # max |d(1-t^2)^3/dt| occurs at |t|=1/sqrt(5).
        delta = 96 / (25 * np.sqrt(5)) * abs(self.eps) / self.widths
        return s[:, 0] - delta, s[:, 1] + delta

    def evaluate(self, z, n=32):
        inp = np.atleast_1d(z)
        if np.any(inp < 0) or np.any(inp > 2.5):
            raise ValueError("outside declared redshifts")
        edges = np.r_[0.0, self.intervals.ravel(), 2.5]
        if np.any(np.diff(edges) <= 0):
            raise ValueError("overlapping pulses")
        nodes, w = rule(n)
        I = np.zeros_like(inp, dtype=float)
        for l, h in itertools.pairwise(edges):
            d = (np.clip(inp, l, h) - l) * 0.5
            u = l + d[:, None] * (1 + nodes)
            I += d * (self.at(u)[0] @ w)
        return self.at(inp)[0], I


def make(reference, other, share):
    m, t = reference.model, reference.theta
    return Change(t[1], ratio(m, t), ratio(other.model, other.theta), share)


def score(model, ref, bench, s):
    sn = bench.sn["des"]
    cc = bench.study.cc
    b = bench.blocks["expanded"]
    r, I = model.evaluate(b.z)
    f = ref.amp[0] * calc(b, r, I)
    c = ref.theta[0] / model.at(cc.z)[0]
    mu = (
        MAG * np.log((1 + sn.hel) * model.evaluate(sn.z)[1])
        + ref.intercept
        + ref.offset * sn.step
    )
    return [sn.W @ (mu - sn.y), cc.W @ (c - cc.y), b.W @ (f - b.y)], c, f


def run(b):
    rows, cells, components, extra = [], [], [], []
    for sample in MAIN:
        fits = load_results(b.args.out, sample, "expanded", b.panel(sample, "expanded"))
        ref = fits["lcdm"]
        stellar = b.study.cc
        panel = b.blocks["expanded"]
        control = make(ref, ref, 0.0)
        base, cc0, fg0 = score(control, ref, b, sample)
        if abs(sum(v @ v for v in base) - ref.chi) > 1e-6:
            raise ValueError("base prediction")
        grid = np.unique(
            np.r_[np.linspace(0, 2.5, 1001), TARGET, PAIR_Z, stellar.z, panel.z]
        )
        for name in ("p1_148", "b4_05_12345"):
            for share in [0.0, 0.25]:
                model = make(ref, fits[name], share)
                lo, hi = model.slopes()
                if lo.min() < 0 or hi.max() > 2:
                    raise ValueError(("log-slope bound", name, lo, hi))
                val = np.prod(model.at(TARGET)[0] ** np.array([-1, 1]))
                structural = np.prod(model.at(PAIR_Z)[0] ** np.array([-1, 1]))
                if abs(val - model.wanted) > 1e-12:
                    raise ValueError(name)
                change, c, f = score(model, ref, b, sample)
                delta = [
                    np.linalg.norm(x - y) ** 2
                    for x, y in zip(change, base, strict=True)
                ]
                cost = sum(x @ x for x in change)
                dist = sum(delta)
                if share == 0.0 and (
                    delta[0] != 0 or max(b.sn["des"].z) >= model.intervals[1, 0]
                ):
                    raise ValueError("changed a low-redshift candle")
                r, s = model.at(grid)
                err = np.max(
                    abs(model.evaluate(grid, 16)[1] - model.evaluate(grid, 32)[1])
                )
                if err > 1e-12:
                    raise ValueError("distance quadrature")
                x = 1 + grid
                rho = r**-2 - model.omega * x**3
                # In GR with conserved dust, (rho_X+p_X)/rho_crit,0.
                null = 2 * s / (3 * r * r) - model.omega * x**3
                key = [sample, name, share]
                rows.append(
                    [
                        *key,
                        model.omega,
                        model.base,
                        val,
                        structural,
                        *model.eps,
                        *lo,
                        *hi,
                        *delta,
                        dist,
                        norm.sf(0.5 * np.sqrt(dist)),
                        cost - ref.chi,
                        err,
                        min(rho),
                        min(null),
                        max(null),
                        np.min(2 * s / (3 * r * r * x**3)),
                    ]
                )
                for j, (zz, ep) in enumerate(
                    zip(model.intervals, model.eps, strict=True)
                ):
                    cells.append([*key, j, *zz, ep, model.widths[j], lo[j], hi[j]])
                for group, block, y0, y1 in [
                    ("cc", stellar, cc0, c),
                    ("geometry", panel, fg0, f),
                ]:
                    for z, q, y, u, v in zip(
                        block.z, block.role, block.y, y0, y1, strict=True
                    ):
                        components.append([*key, group, z, q, y, u, v, v - u])
                for tag in ("pp", "hoyt", "union15", "union17", "union18"):
                    sn = b.sn[tag]
                    d = MAG * np.log(
                        model.evaluate(sn.z)[1] / control.evaluate(sn.z)[1]
                    )
                    extra.append(
                        [*key, tag, np.linalg.norm(sn.W @ d) ** 2, max(abs(d))]
                    )
                print(
                    *key,
                    "fixed d2",
                    dist,
                    "error",
                    norm.sf(0.5 * np.sqrt(dist)),
                    "change in chi2",
                    cost - ref.chi,
                )
    prefix = "sample imitate low_share "
    write(
        b.args.out / "witnesses.csv",
        prefix
        + "omega R0 R R_native low_amp high_amp low_min high_min low_max high_max d2_sn d2_cc d2_geometry d2 optimal_error delta_chi2 rule_gap min_rho min_null max_null max_dust",
        rows,
    )
    write(
        b.args.out / "pulse_cells.csv",
        prefix + "cell a b amplitude width s_min s_max",
        cells,
    )
    write(
        b.args.out / "pulse_data.csv",
        prefix + "block z role y before after change",
        components,
    )
    write(b.args.out / "pulse_candles.csv", prefix + "candle d2 max_abs_mag", extra)


if __name__ == "__main__":
    run(Bench(options()))
