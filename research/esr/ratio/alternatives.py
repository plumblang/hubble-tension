"""Calibration and survey replacements for representatives chosen before the new fits."""

import numpy as np

from joint import FIELDS, MAIN, PROBE, Bench, line, make_panel, trials
from releases import FOCUS, MODELS, options, write

# isort: split
from fitting import Photometry
from forecasts import profile

KEYS = (*FOCUS, "fluid", "b4_12_123456789abc", "b0_12_123456789abc")
SHAPES = (
    "lcdm",
    "p1_148",
    "p2_17",
    "cpl",
    "b4_05_12345",
    "b5_12_123456789abc",
    "fluid",
)


class Limit(Photometry):
    """Exact GLS profile with |step| <= cap, keeping the original covariance."""

    def __init__(self, sn, cap):
        super().__init__(sn, True)
        self.cap = cap
        x, y = self.WX.T
        self.alpha = (x @ y) / (x @ x)
        self.precision = np.linalg.norm(y - self.alpha * x)
        self.yw = np.r_[self.yw, 0.0]

    def clamp(self, beta):
        d = beta[1] - np.clip(beta[1], -self.cap, self.cap)
        return d, beta + d * np.array([self.alpha, -1.0])

    def transform(self, theta, integral, jac):
        v, J, beta = super().transform(theta, integral, jac)
        diff, clipped = self.clamp(beta)
        grad = -self.nuis[1, :-2] @ (5 / np.log(10) * jac / integral[:, None])
        return (
            np.r_[v, self.precision * diff],
            np.vstack([J, self.precision * grad * bool(diff)]),
            clipped,
        )

    def direct(self, m, t):
        _, beta = super().direct(m, t)
        _, new = self.clamp(beta)
        D = m.evaluate(self.sn.z, t)[1]
        residual = self.WX @ new + self.sn.W @ (5 * np.log10(D / self.sn.z)) - self.wy
        return residual @ residual, new


def fits(p, ks=KEYS):
    return {k: trials(p, MODELS[k]) for k in ks}


def branches(solutions):
    found = []
    for r in solutions:
        if not any(
            np.max(np.abs(r.theta - x.theta)) < 0.0002 and abs(r.chi - x.chi) < 1e-6
            for x in found
        ):
            found.append(r)
    return found


def range_witnesses(p, r, candidates, budget):
    ends = []
    for alt in [r, *candidates]:
        if alt is not r and (r.model.label != "cpl" or abs(alt.chi - r.chi) < 1e-6):
            continue
        room = r.chi + budget - alt.chi
        if room > 1e-5:
            _, profile_edges = profile(p, alt, PROBE, room)
            ends.extend(profile_edges)
    return PROBE.operator(r.model)(r.theta)[0], (
        min(ends, key=lambda q: q[0]),
        max(ends, key=lambda q: q[0]),
    )


def plans(b):
    for sn in (*MAIN, "pp", "hoyt", "des_only", "union15", "union17", "union18"):
        for name in b.blocks:
            if sn not in MAIN and name not in (
                "absent_rulers",
                "narrow",
                "expanded",
                "official",
            ):
                continue
            yield sn, name, b.panel(sn, name)


def run(b):
    rows, edges, endpoints, bounds, branch_log = [], [], [], [], []
    for sn, name, p in plans(b):
        print("refitting", sn, name, flush=True)
        for k, (r, all_r) in fits(p).items():
            candidates = branches(all_r)
            if k == "cpl":
                for branch in candidates:
                    branch_log.append([sn, name, branch.chi - r.chi, *line(p, branch)])
            item = line(p, r)
            rows.append([sn, name, *item])
            detailed = sn in MAIN and name in (
                "expanded",
                "narrow",
                "official",
                "absent_pair",
                "absent_rulers",
            )
            if k not in SHAPES or (
                not detailed and (name != "expanded" or k not in ("lcdm", "p1_148"))
            ):
                continue
            for budget in (1.0, 3.841458820694124, 9.0):
                v, ends = range_witnesses(p, r, candidates, budget)
                edges.append([sn, name, k, budget, v, *(x for x, _ in ends)])
                for tag, (x, w) in zip(("low", "high"), ends, strict=True):
                    endpoints.append([sn, name, budget, tag, x, *line(p, w)])
    for name in ("narrow", "expanded"):
        for cap in [
            0.0,
            0.005,
            0.010,
            0.015,
            0.020,
            0.025,
            0.030,
            0.035,
            0.040,
            0.045,
            0.050,
            0.055,
            0.060,
            0.080,
        ]:
            p = make_panel(Limit(b.sn["des"], cap), b.study.cc, b.blocks[name])
            for k, (r, _) in fits(p, SHAPES).items():
                bounds.append([name, cap, *line(p, r)])
    write(b.args.out / "alternative.csv", "sample geometry_set " + FIELDS, rows)
    write(
        b.args.out / "profiles.csv",
        "sample geometry_set model budget R low high",
        edges,
    )
    write(
        b.args.out / "endpoints.csv",
        "sample geometry_set budget end achieved " + FIELDS,
        endpoints,
    )
    write(
        b.args.out / "branches.csv", "sample geometry_set excess " + FIELDS, branch_log
    )
    write(b.args.out / "step_limit.csv", "geometry_set cap " + FIELDS, bounds)


if __name__ == "__main__":
    run(Bench(options()))
