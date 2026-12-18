"""Find witnesses under 23 overlapping restrictions. Never combine the 23 costs."""

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize

from checks import points
from cross_survey import terms
from heritage import BOSS_D, BOSS_H, FIDS, SPEED, Z
from joint import MAIN, Bench, MixedPool, check, ratio
from releases import AP, DH, DM, DV, HDM, MODELS, options, write
from reserve import NONE
from ruler_profile import Geometry

FOCUS = (
    "lcdm",
    "cpl",
    "fluid",
    "p1_48",
    "p1_148",
    "p2_17",
    "b4_05_12345",
    "b4_12_123456789abc",
    "b0_12_123456789abc",
    "b2_05_13",
    "b2_10_a",
    "b2_12_c",
)
GUARD = 5.0e-6


def band(a):
    # A sufficient condition for a witness. Ignore secondary islands in this optimizer only.
    return max(a, key=lambda pair: pair[1] - pair[0])


class Bounds:
    def __init__(self, g):
        self.g = g
        self.pool = MixedPool(g.z)
        self.keys = list(g.obs)
        self.sizes = np.array([len(b.z) for b in g.obs.values()])
        self.offsets = np.r_[0, np.cumsum(self.sizes)[:-1]]
        self.picks = np.concatenate([j for _, _, j, _ in g.tests])
        self.budget = np.array([t[-1] for t in g.tests])
        self.W = block_diag(*[b.W for b in g.obs.values()])
        self.y = np.concatenate([b.y for b in g.obs.values()])
        roles = np.concatenate([b.role for b in g.obs.values()])
        z = g.z[self.picks]
        pp = {
            DH: (1, 0, 1),
            DM: (0, 1, 1),
            DV: (1 / 3, 2 / 3, np.cbrt(z)),
            AP: (-1, 1, 1),
            HDM: (1, -1, 1),
            BOSS_H: (-1, 0, SPEED / FIDS),
            BOSS_D: (0, 1, FIDS),
            "H_scaled": (-1, 0, SPEED / FIDS),
            "DA_scaled": (0, 1, FIDS / (1 + z)),
        }
        self.a, self.b, self.f = [
            np.select(
                [roles == r for r in pp],
                [val[k] for val in pp.values()],
                default=np.nan,
            )
            for k in range(3)
        ]
        self.lo, self.hi = np.array(
            [
                (0.306, 0.366),
                band(g.grids.mgs),
                band(g.grids.elg),
                *[(a[0], a[-1]) for a in g.grids.profiles.lya.grid],
            ]
        ).T
        self.labels = [
            *self.keys,
            "lya",
            *[
                k + "_" + tail
                for tail in ("min", "max")
                for k in ("sixdf", "mgs", "elg", "lya_parallel", "lya_transverse")
            ],
        ]
        if not np.isfinite(self.f).all():
            raise ValueError("unknown geometry role")

    def scores(self, x, eval_shape):
        amp = x[-1]
        r, i, dr, di = eval_shape(x[:-1])
        H = amp * r
        M = amp * i
        # H denotes D_H/r_d here, not the expansion rate.
        h = np.column_stack((dr / r[:, None], np.full(len(r), 1 / amp)))
        d = np.column_stack((di / i[:, None], np.full(len(i), 1 / amp)))
        t = self.picks
        v = self.f * H[t] ** self.a * M[t] ** self.b
        jac = v[:, None] * (self.a[:, None] * h[t] + self.b[:, None] * d[t])
        res = self.W @ (v - self.y)
        gauss = 1.0 - np.add.reduceat(res * res, self.offsets) / self.budget
        gj = (
            -2
            * np.add.reduceat(res[:, None] * (self.W @ jac), self.offsets, axis=0)
            / self.budget[:, None]
        )
        j = self.g.end
        dv = np.cbrt(Z * M[j] ** 2 * H[j])
        val = np.array(
            [
                1.027369826 / dv[0],
                148.69 * dv[1] / 638.95,
                dv[2],
                H[j[3]] / 8.60106090298697,
                M[j[3]] / 39.2035356790606,
            ]
        )
        der = (2 * d[j] + h[j]) / 3
        der = val[:, None] * np.stack([-der[0], der[1], der[2], h[j[3]], d[j[3]]])
        # A bilinear cell and its gradient. Keep the grid limits as extra constraints.
        a, b = self.g.grids.profiles.lya.grid
        u, w = np.clip(val[3:], self.lo[3:], self.hi[3:])
        k, l = [
            min(max(0, int(np.searchsorted(t, f)) - 1), len(t) - 2)
            for t, f in [(a, u), (b, w)]
        ]
        dx, dy = a[k + 1] - a[k], b[l + 1] - b[l]
        m = (u - a[k]) / dx
        n = (w - b[l]) / dy
        q = self.g.grids.profiles.lya.values[k : k + 2, l : l + 2]
        v0, v1 = q @ np.array([1.0 - n, n])
        lya = v0 * (1.0 - m) + v1 * m - 9654.560978814961
        dl = np.array(
            [(v1 - v0) / dx, (np.array([1.0 - m, m]) @ (q[:, 1] - q[:, 0])) / dy]
        )
        dl *= (val[3:] >= self.lo[3:]) & (val[3:] <= self.hi[3:])
        cut = 6.398435156291912
        return (
            np.r_[
                gauss,
                1.0 - lya / cut,
                (val - self.lo) / self.lo,
                (self.hi - val) / self.hi,
            ],
            np.vstack(
                [
                    gj,
                    -dl @ der[3:] / cut,
                    der / self.lo[:, None],
                    -der / self.hi[:, None],
                ]
            ),
        )

    def confirm(self, m, x, slack):
        r, i = m.evaluate(self.g.z, x[:-1])
        for a, (key, g, t, k) in zip(
            slack[: len(self.keys)], self.g.tests, strict=True
        ):
            p, q, y = terms(key, g, r[t], i[t])
            v = p * x[-1] + q / x[-1] - y
            if abs(k * (1 - a) - v @ v) > 1.0e-5:
                raise ValueError("score derivative path")
        costs = list(
            self.g.grids.profiles.evaluate(x[-1], r[self.g.end], i[self.g.end])
        )
        if any(not np.isfinite(v) or v >= k for _, _, v, k in costs):
            raise ValueError("profile mismatch")
        if abs(1 - costs[3][2] / costs[3][3] - slack[len(self.keys)]) > 1.0e-7:
            raise ValueError("bilinear interpolation")
        _, _, regions, _ = self.g.allowed(m, x[:-1])
        if not any(a < x[-1] < b for a, b in regions):
            raise ValueError("missing common scale")


def fit(p, box, m, starts, *, equality=None):
    full = p.predictor(m)
    model = box.pool.at(m)
    low, high, _ = m.box()
    # Rescaling improves SLSQP conditioning. Only affirmative witnesses count.
    scale = np.r_[8.0, np.maximum(0.1, np.abs(starts[1][1][1:-1]) * 0.25), 1.0]
    l = np.r_[low, 1.0e-5] / scale
    u = np.r_[high, 1.0e5] / scale

    def obj(v):
        r, J = full(np.clip(v * scale, np.r_[low, 0], np.r_[high, np.inf])[:-1])
        return r @ r / 10, np.r_[2 * r @ J, 0.0] * scale / 10

    state = None

    def cuts(v):
        nonlocal state
        if state is None or not np.array_equal(v, state[0]):
            slack, jac = box.scores(np.maximum(v * scale, np.r_[low, 1e-8]), model)
            state = (v.copy(), slack - GUARD, jac * scale)
        return state

    bound = {"type": "ineq", "fun": lambda v: cuts(v)[1], "jac": lambda v: cuts(v)[2]}
    constraints = [bound]
    if equality is not None:
        constraints.append(
            {
                "type": "eq",
                "fun": lambda v: equality(v * scale)[0],
                "jac": lambda v: equality(v * scale)[1] * scale,
            }
        )
    best = None
    for name, x in starts:
        result = minimize(
            obj,
            x / scale,
            jac=True,
            bounds=list(zip(l, u, strict=True)),
            method="SLSQP",
            constraints=constraints,
            options={"ftol": 1.0e-10, "maxiter": 160},
        )
        for label, val in [(name, x), (name + "_refit", result.x * scale)]:
            val = np.clip(val, np.r_[low, 1e-5], np.r_[high, 1e5])
            slack, _ = box.scores(val, model)
            if equality is not None and np.max(abs(equality(val)[0])) > 2e-10:
                continue
            if np.min(slack) < 0.5 * GUARD:
                continue
            f = p.result(m, val[:-1])
            if best is None or best[0].chi > f.chi:
                box.confirm(m, val, slack)
                check(p, f)
                best = f, val[-1], slack, label
    return best


def run(b):
    box = Bounds(Geometry(b))
    rows = []
    for s in MAIN:
        p = b.panel(s, NONE)
        data = {
            tag: points(b.args.out, s, tag)
            for tag in [NONE, "expanded", "chain_expanded", "sdss", "desi1"]
        }
        for k in FOCUS:
            m = MODELS[k]
            v = data[NONE][k]
            starts = []
            for tag, panel in data.items():
                pt = panel[k]
                a, _, live, _ = box.g.allowed(m, pt.theta)
                amp = (
                    np.mean(band(live)) if live else pt.amp if pt.amp is not None else a
                )
                starts.append((tag, np.r_[pt.theta, amp]))
            origin = p.result(m, v.theta)
            out = fit(p, box, m, starts)
            base = [s, k, origin.chi, origin.score, origin.offset, ratio(m, v.theta)]
            if out is None:
                rows.append([*base, "open", *([""] * 22)])
                continue
            f, amp, slack, source = out
            active = "|".join(box.labels[i] for i in np.flatnonzero(slack < 2 * GUARD))
            rows.append(
                [
                    *base,
                    "witness",
                    f.chi,
                    f.score,
                    f.chi - origin.chi,
                    f.offset,
                    ratio(m, f.theta),
                    source,
                    active,
                    min(slack),
                    format(amp, ".17g"),
                    *[format(v, ".17g") for v in f.theta],
                    *([""] * (13 - len(f.theta))),
                ]
            )
            print(s, k, f.chi - origin.chi, active, flush=True)
    write(
        b.args.out / "accommodation.csv",
        "sample model old_chi2 old_Q old_shift old_R result chi2 Q loss shift R start tight margin amplitude h "
        + " ".join("p" + str(i) for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
