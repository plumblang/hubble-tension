"""Profile an external five-disk compatibility condition. Do not combine scores."""

import numpy as np
from scipy.optimize import minimize

from observations import options, write, C
from search import Study, PANELS
from histories import menu
from external import disks, masers

CUT = 11.0705


def cost(model, t, values):
    low, high, vel, sigma = values.T
    z = vel / C

    def value(z):
        r, D = model.evaluate(z, t)
        da = C / t[0] * D / (1 + z)
        return da, (C / t[0] * r - da) / (1 + z)

    raw, _ = value(z)
    target = np.clip(raw, low + 1e-6, high - 1e-6)
    for _ in range(6):
        x, grad = value(z)
        if min(grad) <= 0:
            raise ValueError("distance branch")
        z = z + (target - x) / grad
    if min(z) < 0 or max(z) > 0.1 or max(abs(value(z)[0] - target)) > 1e-7:
        raise ValueError("velocity profile")
    return np.sum((C * z - vel) ** 2 / (sigma**2 + 250**2))


def refit(panel, baseline, values):
    model = baseline.model
    lo, hi, start = model.box()
    residual = panel.predictor(model)

    def increase(x):
        r, _ = residual(x * start)
        return r @ r - baseline.chi

    def velocity(x):
        return cost(model, x * start, values)

    seed = baseline.theta / start
    outputs = [("frozen", seed)]
    if velocity(seed) > CUT:
        for label, func, bound, threshold in [
            ("within_9", velocity, increase, 9.0),
            ("reach_cut", increase, velocity, CUT),
        ]:
            opts = []
            for init in (
                seed,
                np.ones_like(seed),
                np.array([1.07, seed[1]]),
                np.array([0.95, 1.5]),
            ):
                res = minimize(
                    lambda x: func(x) / 100,
                    init,
                    method="SLSQP",
                    bounds=list(zip(lo / start, hi / start, strict=True)),
                    constraints=[
                        dict(type="ineq", fun=lambda x: (threshold - bound(x)) / 10)
                    ],
                    options=dict(ftol=1e-12, maxiter=500),
                )
                if res.success and bound(res.x) <= threshold + 1e-6:
                    opts.append(res)
            if not opts:
                raise ValueError((label, "no converged solution"))
            outputs.append((label, min(opts, key=lambda opt: opt.fun).x))
    for label, x in outputs:
        r = panel.result(model, x * start)
        if abs(panel.sn.direct(model, r.theta)[0] - r.sn) > 1e-5:
            raise ValueError("unbinned profile")
        slow = sum(
            row[-1] ** 2 for row in masers(r, list(zip(range(5), values, strict=True)))
        )
        if abs(slow - velocity(x)) > 1e-6:
            raise ValueError("distance inverse")
        yield [
            label,
            *r.theta,
            r.offset,
            increase(x),
            velocity(x),
            r.sn,
            r.clocks,
            r.bao,
        ]


def main():
    a = options()
    study = Study(a)
    values = np.array([v for _, v in disks(study.lib)][:5])
    rows = []
    for name in ["des", "des_step", "des_late", "des_late_step", "pp", "pp_ceph"]:
        p = study.panel(PANELS[name])
        for model in ["lcdm", "stretch"]:
            r = p.fit(menu()[model])
            rows.extend([[name, model, *row] for row in refit(p, r, values)])
    write(
        a.out / "disk_refits.csv",
        "panel model type h p1 offset train_increase flow sn clocks geometry",
        rows,
    )


if __name__ == "__main__":
    main()
