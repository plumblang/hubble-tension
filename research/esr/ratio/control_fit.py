"""Test the two nearest penalized competitors under specified matter models."""

import numpy as np

from accommodate import GUARD, fit
from high_fit import Extension
from high_forest import Z, variants
from joint import MAIN, Bench, ratio
from local_disks import hosts
from menu_refit import AllLimits
from menu_summary import snapshot
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from disk_refit import CUT, cost
from observations import C

X = 1 + Z
LAWS = {
    "fluid": {"dust025": 0.25, "dust030": 0.30},
    "cpl": {"canonical": 0.0, "buffer": 0.02},
}


def limits(m, t, level):
    if m.name == "fluid":
        a, n = t[1:]
        log = np.log([1.0, X])
        cap = n * a / 3 * np.exp((n - 3) * log)
        return cap - level, np.column_stack([np.zeros(2), cap / a, cap * (log + 1 / n)])
    if m.name == "cpl":
        tilt = np.array([0.0, Z / X])
        w = t[2] + t[3] * tilt
        return 1 + w - level, np.column_stack([np.zeros((2, 2)), np.ones(2), tilt])
    raise ValueError("unsupported equation")


class Physical(Extension):
    def select(self, m, level):
        self.use(m)
        self.model = m
        self.level = level
        self.labels.extend(("start", "end"))

    def scores(self, x, fn):
        l, J = super().scores(x, fn)
        gap, jac = limits(self.model, x[:-1], self.level)
        return np.r_[l, gap], np.vstack([J, np.c_[jac, np.zeros(2)]])

    def confirm(self, m, x, slack):
        super().confirm(m, x, slack[:-2])
        if min(limits(m, x[:-1], self.level)[0]) <= 0:
            raise ValueError("sign condition")


def run(b):
    a = b.args
    disks = np.array([r for _, r in hosts(a)])
    box = Physical(AllLimits(b), next(variants(a)))
    fits, barotropic = [], []
    for s in MAIN:
        orig = {
            k: (t, A)
            for fit, label, k, t, A in snapshot(a)
            if fit == "continued" and label == s
        }
        p = b.panel(s, NONE)
        t0, A0 = orig["lcdm"]
        base = p.result(MODELS["lcdm"], t0)
        t, A = orig["fluid"]
        u, n = t[1:]
        w = n / 3 - 1
        for k in (0.001, 0.01, 0.05, 0.1, 0.2):
            factor = (k * C / 100) ** 2
            barotropic.append(
                [
                    s,
                    k,
                    n,
                    w,
                    np.sqrt(abs(w)),
                    w * factor,
                    1.5 * u * (1 + w),
                    3 / factor,
                    "negative"
                    if w < 0
                    else "pressure"
                    if w * factor > 1
                    else "small_today",
                    base.chi - p.result(MODELS["fluid"], t).chi,
                ]
            )
        for k, target in LAWS.items():
            m = MODELS[k]
            t, A = orig[k]
            original = p.result(m, t)
            for law, d in target.items():
                box.select(m, d)
                start = np.r_[t, A]
                if k == "fluid":
                    nesting = np.r_[t0, 3.0, A0]
                    interior = np.r_[t0[0], 0.32, 3.0, A0]
                else:
                    nesting = np.r_[t0, -1.0, 0.0, A0]
                    interior = np.r_[t0, -0.9, 0.0, A0]
                starts = [("given", start), ("lcdm", nesting), ("inside", interior)]
                fit_point = fit(p, box, m, starts)
                if fit_point is None:
                    raise ValueError(("no witness", s, law))
                f, ruler, g, key = fit_point
                raw = limits(m, t, d)[0]
                alt = limits(m, f.theta, d)[0]
                mcp = cost(m, f.theta, disks)
                tight = "|".join(box.labels[j] for j in np.flatnonzero(g < 2 * GUARD))
                fits.append(
                    [
                        s,
                        k,
                        law,
                        d,
                        key,
                        *raw,
                        *alt,
                        min(g),
                        f.chi - original.chi,
                        f.chi - base.chi,
                        f.score - base.score,
                        f.sn,
                        f.clocks,
                        f.offset,
                        ratio(m, f.theta),
                        mcp,
                        "inside" if mcp <= CUT else "conflict",
                        tight,
                        format(ruler, ".17g"),
                        *[format(v, ".17g") for v in f.theta],
                        *([""] * (4 - len(f.theta))),
                    ]
                )
    write(
        a.out / "control_fit.csv",
        "sample model law threshold seed given_start given_end start end margin cost vs_lcdm delta_Q sn cc step R flow mcp tight amplitude h p1 p2 p3",
        fits,
    )
    write(
        a.out / "control_pressure.csv",
        "sample k n w abs_speed pressure_term source_scale delta_n_unit regime cost_n3",
        barotropic,
    )


if __name__ == "__main__":
    run(Bench(options()))
