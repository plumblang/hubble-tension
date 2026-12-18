"""Match an exact new high-redshift clock by changing only the Hubble scale."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from age_shape import read
from monotone import check
from observations import options, write
from search import Study
from transfer import fitted


@dataclass
class Clock:
    key: str
    fit: object
    panel: object

    def __post_init__(self):
        m, t = self.fit.model, self.fit.theta
        if m.label in ("doubleexp", "cubic") or self.panel.sn.ladder:
            raise ValueError("scale changes shape or an absolute intercept")
        z, W = self.panel.cc.z, self.panel.cc.W
        self.h = t[0]
        self.dt = m.elapsed(t)
        self.b = self.h * self.dt
        v = W @ (1 / m.evaluate(z, t)[0])
        y = W @ self.panel.cc.y
        self.norm = v @ v
        self.opt = v @ y / self.norm
        self.label = m.label
        if not 40 < self.opt < 110 or abs(self.h - self.opt) > 1e-3:
            raise ValueError((m.label, self.h, self.opt))

    def match(self, duration):
        t = self.fit.theta.copy()
        t[0] = self.b / duration
        if not 40 <= t[0] <= 110:
            raise ValueError("outside H0 limits")
        m = self.fit.model
        r = self.panel.result(m, t)
        check(self.panel, r)
        if (
            abs(m.elapsed(t) - duration) > 1e-11
            or max(abs(r.sn - self.fit.sn), abs(r.bao - self.fit.bao)) > 1e-6
        ):
            raise ValueError("scale affects another observable")
        cost = r.chi - self.fit.chi
        expected = self.norm * ((t[0] - self.opt) ** 2 - (self.h - self.opt) ** 2)
        if abs(cost - expected) > 1e-6:
            raise ValueError("clock cost")
        return t[0], cost

    def bounds(self, extra):
        width = np.sqrt(extra / self.norm + (self.h - self.opt) ** 2)
        return self.b / min(110, self.opt + width), self.b / max(40, self.opt - width)


def intersection(cases, extra):
    lo, hi = np.array([c.bounds(extra) for c in cases]).T
    return max(lo), min(hi), int(np.argmax(lo)), int(np.argmin(hi))


def centre(cases):
    def gap(v):
        a, b, _, _ = intersection(cases, v)
        return a - b

    cost = brentq(gap, 0, 100)
    a, b, i, j = intersection(cases, cost)
    return (a + b) / 2, cost, i, j


def run(study):
    out = study.args.out
    blocks = {
        "des": read(out, "menu_audits") + read(out, "monotone_audits"),
        "des_step": read(out, "offset_audits"),
    }
    passed = {
        k: {r["model"] for r in v if r["status"] == "consistent"}
        for k, v in blocks.items()
    }
    joint = passed["des"] & passed["des_step"]
    rows = []
    cases = {}
    for key in blocks:
        panel, fits = fitted(study, key)
        selected = [Clock(key, fits[k], panel) for k in sorted(passed[key])]
        cases[key] = selected
        ref = next(c for c in selected if c.label == "lcdm")
        for c in selected:
            rows.append(
                [
                    key,
                    c.label,
                    int(c.label in joint),
                    c.h,
                    c.dt,
                    c.opt,
                    c.norm,
                    *ref.match(c.dt),
                    *c.match(ref.dt),
                    *c.bounds(1),
                    *c.bounds(9),
                ]
            )
    write(
        out / "age_matches.csv",
        "panel model both H0 dt_Gyr optimum clock_weight null_H0 null_cost reverse_H0 reverse_cost low1 high1 low9 high9",
        rows,
    )
    summaries = []
    witnesses = []
    for key in (*blocks, "both"):
        selected = (
            cases[key]
            if key in blocks
            else [c for group in cases.values() for c in group if c.label in joint]
        )
        duration, cost, i, j = centre(selected)
        lower, upper, *_ = intersection(selected, 9)
        summaries.append(
            [
                key,
                len(selected),
                duration,
                cost,
                selected[i].key,
                selected[i].label,
                selected[j].key,
                selected[j].label,
                lower,
                upper,
            ]
        )
        for c in selected:
            h, val = c.match(duration)
            if val > cost + 1e-6:
                raise ValueError("outside intersection")
            witnesses.append(
                [key, c.key, c.label, duration, h, val, c.fit.clocks + val]
            )
    for group in cases.values():
        for c in group:
            h, val = c.match(0.680)
            witnesses.append(
                ["fixed", c.key, c.label, 0.680, h, val, c.fit.clocks + val]
            )
    write(
        out / "age_common.csv",
        "selection n dt_Gyr cost lower_panel lower_model upper_panel upper_model low9 high9",
        summaries,
    )
    write(
        out / "age_witnesses.csv",
        "selection panel model dt_Gyr H0 cost clock_chi2",
        witnesses,
    )


if __name__ == "__main__":
    run(Study(options(), write_overlap=False))
