"""Local profile witnesses at a finite set of future direct measurements."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize

from histories import T, W
from monotone import MixedPool
from observations import K, C, options, write
from search import Study, PANELS
from validation import results, PROBES


@dataclass(frozen=True)
class Forecast:
    kind: str
    z: float
    end: float = 0

    def operator(self, model):
        if self.kind == "age_Gyr":
            z = self.z + (self.end - self.z) * T
            weights = K * (self.end - self.z) * W / (1 + z)
        elif self.end:
            z = np.array([self.z, self.end])
        else:
            z = np.array([self.z])
        evaluate = MixedPool(z).at(model)

        def predict(theta):
            h = theta[0]
            dh = np.zeros_like(theta)
            dh[0] = 1.0
            r, area, dr, dI = evaluate(theta)
            if self.kind == "age_Gyr":
                return weights @ r / h, weights @ dr / h - dh * (weights @ r) / h**2
            if self.kind == "DL_Mpc":
                value = C * (1 + z[0]) * area[0] / h
                return value, value * (dI[0] / area[0] - dh / h)
            if self.kind == "DL_ratio":
                v = (1 + z[0]) * area[0] / ((1 + z[1]) * area[1])
                return v, v * (dI[0] / area[0] - dI[1] / area[1])
            if self.kind == "H_ratio":
                v = r[1] / r[0]
                return v, v * (dr[1] / r[1] - dr[0] / r[0])
            H = h / r[0]
            J = dh / r[0] - H * dr[0] / r[0]
            if self.kind == "H":
                return H, J
            if self.kind == "drift_cm_s_decade":
                # c in km/s. 1e5 cm/km * ten years / Gyr = 1e-3.
                factor = C * 1e-3 / K
                return factor * (h - H / (1 + z[0])), factor * (dh - J / (1 + z[0]))
            raise ValueError(self.kind)

        return predict


DRIFT = "drift_cm_s_decade"
TESTS = [
    Forecast("age_Gyr", 1.8, 2.2),
    Forecast("age_Gyr", 0.55, 0.7),
    Forecast("H", 2.0),
    Forecast("H_ratio", 0.7, 1.5),
    Forecast("H_ratio", 0.1, 0.25),
    Forecast("DL_ratio", 0.05, 0.4),
    Forecast("DL_Mpc", 3017 / C),
    *[Forecast(DRIFT, z) for z in (0.1, 0.7, 2.0)],
]


def profile(panel, result, obs, budget):
    theta = result.theta
    fit = panel.predictor(result.model)
    fn = obs.operator(result.model)
    low, high, scale = result.model.box()
    scale = 1 / np.maximum(0.05, np.linalg.norm(fit(theta)[1], axis=0))
    best = fn(theta)[0]
    norm = max(np.linalg.norm(fn(theta)[1] * scale), 1e-4)
    bounds = list(zip(low / scale, high / scale, strict=True))

    def excess(x):
        r, J = fit(x * scale)
        return (budget + result.chi - r @ r) / 10, -(r @ J) * scale / 5

    rule = {
        "type": "ineq",
        "fun": lambda x: excess(x)[0],
        "jac": lambda x: excess(x)[1],
    }
    edges = []
    for sign in (1, -1):

        def goal(x):
            v, j = fn(x * scale)
            a = sign / norm
            return (v - best) * a, j * scale * a

        pos = theta / scale
        for tol in (1e-10, 1e-9, 1e-8):
            sol = minimize(
                goal,
                pos,
                method="SLSQP",
                jac=True,
                bounds=bounds,
                constraints=rule,
                options={"maxiter": 700, "ftol": tol},
            )
            pos = sol.x
            if sol.success:
                break
        r = panel.result(result.model, pos * scale)
        if not sol.success or r.chi > result.chi + budget + 1e-5 or not r.ok:
            raise ValueError((r.model, obs, sol.message, r.chi - result.chi, budget))
        if abs(panel.sn.direct(r.model, r.theta)[0] - r.sn) > 1e-5:
            raise ValueError("direct likelihood")
        v = fn(r.theta)[0]
        if sign * (v - best) > 1e-7:
            raise ValueError("wrong direction")
        edges.append((v, r))
    return best, edges


def main():
    args = options()
    study = Study(args)
    records = []
    witnesses = []
    pairs = []
    intervals = {}
    for name in ("des", "des_step"):
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(args.out, name, panel)}
        for key in PROBES:
            r = fits[key]
            for obs in TESTS:
                for budget in (1, 9):
                    best, edges = profile(panel, r, obs, budget)
                    low, high = [v for v, _ in edges]
                    records.append(
                        [name, key, obs.kind, obs.z, obs.end, budget, best, low, high]
                    )
                    intervals[name, key, obs, budget] = np.array([low, best, high])
                    for label, (val, edge) in zip(("lo", "hi"), edges, strict=True):
                        witnesses.append(
                            [
                                name,
                                key,
                                obs.kind,
                                obs.z,
                                obs.end,
                                budget,
                                label,
                                val,
                                edge.chi - r.chi,
                                edge.offset,
                                *edge.theta,
                                *([""] * (13 - len(edge.theta))),
                            ]
                        )
            print(name, key, flush=True)
    # Compare a fixed expansion explanation with a refitted reference plus
    # one legacy offset. Also compare when both are allowed the offset.
    for key in PROBES[1:]:
        for obs in TESTS:
            for name in ("des", "des_step"):
                for budget in (1, 9):
                    ref = intervals["des_step", "lcdm", obs, budget]
                    alt = intervals[name, key, obs, budget]
                    gap = max(ref[0] - alt[2], alt[0] - ref[2], 0.0)
                    pairs.append(
                        [
                            name,
                            key,
                            obs.kind,
                            obs.z,
                            obs.end,
                            budget,
                            ref[1],
                            alt[1],
                            alt[1] - ref[1],
                            gap,
                            gap / 2,
                        ]
                    )
    header = "panel model observable z end budget "
    write(args.out / "forecasts.csv", header + "central lo hi", records)
    write(
        args.out / "future.csv",
        header + "reference_step candidate signed_difference gap radius",
        pairs,
    )
    write(
        args.out / "forecast_points.csv",
        header + "edge value cost step h " + " ".join(f"p{i}" for i in range(1, 13)),
        witnesses,
    )


if __name__ == "__main__":
    main()
