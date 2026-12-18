"""How far is the no-ruler training optimum from one feasible common calibration?"""

from functools import lru_cache

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2

from checks import points
from cross_survey import WHOLE, Domains, intersect, limits, panels, terms
from heritage import Z
from joint import MAIN, Bench, ratio
from predictions import TAIL
from releases import MODELS, options, write
from reserve import NONE


class Geometry:
    def __init__(self, b):
        self.obs = panels(b)
        self.grids = Domains(b.args)
        cut = {k: chi2.isf(TAIL, len(g.z)) for k, g in self.obs.items()}
        xy = np.concatenate([g.z for g in self.obs.values()] + [Z])
        self.z, idx = np.unique(xy, return_inverse=True)
        i = 0
        self.tests = []
        for k, g in self.obs.items():
            self.tests.append((k, g, idx[i : i + len(g.z)], cut[k]))
            i += len(g.z)
        self.end = idx[i:]

    def allowed(self, m, t):
        R, I = m.evaluate(self.z, t)
        live = WHOLE
        detail = {}
        for k, g, j, cut in self.tests:
            a, _, region = limits(*terms(k, g, R[j], I[j]), cut)
            if k == "low":
                origin = a
            detail[k] = region
            live = intersect(live, region)
        allowed = live
        for k, _, region in self.grids.intervals(R[self.end], I[self.end]):
            detail[k] = region
            allowed = intersect(allowed, region)
        return origin, live, allowed, detail


def profile(b):
    p = b.panel("des_step", NONE)
    m = MODELS["lcdm"]
    geom = Geometry(b)
    x, y = p.sn.WX.T
    precision = np.linalg.norm(y - x * ((x @ y) / (x @ x))) ** 2
    lo, hi, _ = m.box()

    @lru_cache(maxsize=4096)
    def fit(o):
        E = p.cc.W @ np.sqrt(1 + o * ((1 + p.cc.z) ** 3 - 1))
        h = np.clip((E @ p.data[1]) / (E @ E), lo[0], hi[0])
        return p.result(m, np.array([h, o]))

    def cost(o, shift):
        f = fit(o)
        return f.chi + (0 if shift is None else precision * (shift - f.offset) ** 2)

    def pick(shift):
        return minimize_scalar(
            lambda v: cost(v, shift),
            bounds=(lo[1], hi[1]),
            method="bounded",
            options={"xatol": 1e-12},
        ).x

    opt = [pick(0), pick(None)]
    for s, o, v in zip(MAIN, opt, [0, None], strict=True):
        pt = points(b.args.out, s, NONE)["lcdm"]
        if (
            abs(o - pt.theta[1]) > 1e-7
            or abs(cost(o, v) - b.panel(s, NONE).result(m, pt.theta).chi) > 1e-6
        ):
            raise ValueError("profile mismatch")

    @lru_cache(maxsize=2048)
    def geometry(o):
        return geom.allowed(m, np.array([70.0, o]))

    def runs(o):
        a, _, regions, _ = geometry(o)
        return (bool(regions), any(l <= a <= h for l, h in regions))

    def edge(left, right, index):
        initial = runs(left)[index]
        for _ in range(35):
            mid = (left + right) / 2
            if runs(mid)[index] == initial:
                left = mid
            else:
                right = mid
        return left if initial else right

    grid = np.linspace(lo[1], hi[1], 941)
    answers = np.array([runs(o) for o in grid])
    rows, illustrations = [], []
    for j, tag in enumerate(("any", "low")):
        cuts = np.flatnonzero(np.diff(answers[:, j]))
        if len(cuts) != 2 or answers[0, j] or answers[-1, j]:
            raise ValueError(("profile components", cuts))
        low, high = [edge(grid[i], grid[i + 1], j) for i in cuts]
        if not (low < opt[1] < high < opt[0]):
            raise ValueError(("check calibration branches", low, high, opt))
        delta = brentq(
            lambda shift, high=high: pick(shift) - high,
            0,
            fit(opt[1]).offset,
            xtol=1e-10,
        )
        for label, omega, step in [
            ("common", opt[0], 0.0),
            ("common_refit", high, 0.0),
            ("step_transition", high, delta),
            ("free", opt[1], None),
            ("low_edge", low, None),
        ]:
            f = fit(omega)
            a, gauss, allowed, details = geometry(omega)
            preferred = a if j == 1 or not allowed else float(np.clip(a, *allowed[0]))
            measures = list(
                geom.grids.profiles.evaluate(preferred, *m.evaluate(Z, f.theta))
            )
            v = [val for _, _, val, _ in measures]
            rows.append(
                [
                    tag,
                    label,
                    omega,
                    f.theta[0],
                    step if step is not None else f.offset,
                    cost(omega, step),
                    cost(omega, step) - cost(opt[0], 0),
                    cost(omega, step) - cost(opt[1], None),
                    ratio(m, f.theta),
                    a,
                    preferred,
                    *gauss[0],
                    *(details["lya"][0] if details["lya"] else ("", "")),
                    int(runs(omega)[j]),
                    *v,
                ]
            )
            if j == 0 and label == "common":
                for name, ranges in details.items():
                    if ranges == WHOLE:
                        continue
                    if not ranges:
                        illustrations.append([name, 0, "", ""])
                    for i, (l, h) in enumerate(ranges):
                        illustrations.append([name, i + 1, l, h])
        print(tag, low, high, delta, cost(high, 0) - cost(opt[0], 0))
    write(
        b.args.out / "ruler_profile.csv",
        "scale case omega h shift chi2 change_common change_free R low_A A gaussian_min gaussian_max forest_min forest_max feasible sixdf mgs elg lya",
        rows,
    )
    write(b.args.out / "ruler_conflict.csv", "test interval min max", illustrations)


if __name__ == "__main__":
    profile(Bench(options()))
