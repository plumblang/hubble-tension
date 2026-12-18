"""Separate a residual step direction from genuinely different distance curvature."""

import numpy as np
from scipy.optimize import least_squares, brentq
from fitting import MAG
from observations import options, write
from search import Study, PANELS
from validation import results, PROBES


def profile(panel, starts, width, tau):
    model = starts[0].model
    pred = panel.predictor(model)
    evaluate = panel.pool.at(model)
    total = np.hypot(width, tau)

    def both(theta):
        y, J = pred(theta)
        _, area, _, jac = evaluate(theta)
        step = pred(theta, True)[2][1]
        d = -panel.sn.nuis[1, :-2] @ (MAG * jac[panel.s] / area[panel.s, None])
        return np.append(y, step / total), np.vstack([J, d / total])

    lo, hi, _ = model.box()
    sols = []
    for start in starts:
        sol = least_squares(
            lambda t: both(t)[0],
            start.theta,
            jac=lambda t: both(t)[1],
            bounds=(lo, hi),
            ftol=1e-12,
            xtol=1e-11,
            gtol=1e-10,
            x_scale="jac",
            max_nfev=700,
        )
        if sol.success:
            sols.append(sol)
    if not sols:
        raise ValueError(model.label)
    opt = min(sols, key=lambda s: s.cost)
    res = panel.result(model, opt.x)
    shift = res.offset * tau**2 / total**2
    penalty = (shift / tau) ** 2 if tau else 0.0
    # Recompute directly with the released precision, fixing the penalized
    # step and profiling only the common intercept.
    sn = panel.sn.sn
    y = (
        sn.y
        - MAG * np.log((1 + sn.hel) * model.evaluate(sn.z, res.theta)[1])
        - shift * sn.step
    )
    x = sn.W @ np.ones(len(y))
    b = sn.W @ y
    photometry = np.linalg.norm(b - x * (x @ b) / (x @ x)) ** 2
    chi = photometry + res.clocks + res.bao + penalty
    if abs(chi - 2 * opt.cost) > 1e-5:
        raise ValueError("penalty projection")
    return chi, shift, penalty, photometry, res.clocks, res.bao


def decomposition(s, reference, alt):
    # A common absolute magnitude is removed from both shape difference and step.
    unit = s.W @ np.ones(len(s.z))

    def center(y):
        b = s.W @ y
        return b - unit * (unit @ b) / (unit @ unit)

    step = center(s.step)

    def event(r):
        return r.model.evaluate(s.z, r.theta)[1]

    d = center(MAG * np.log(event(alt) / event(reference)))
    shift = step @ d / (step @ step)
    projected = shift * step
    remainder = d - projected
    if abs(d @ d - projected @ projected - remainder @ remainder) > 1e-9:
        raise ValueError("projection")
    return (
        shift,
        d @ d,
        projected @ projected,
        remainder @ remainder,
        (projected @ projected) / (d @ d),
    )


def main():
    args = options()
    study = Study(args)
    panels = [study.panel(PANELS[name]) for name in ("des", "des_step")]
    fixed, free = [
        {r.model.label: r for r in results(args.out, name, p)}
        for name, p in zip(("des", "des_step"), panels, strict=True)
    ]
    width = np.linalg.norm(panels[1].sn.proj[1])
    direction = []
    for key in PROBES[1:]:
        row = decomposition(study.sn["des"], fixed["lcdm"], fixed[key])
        delta = panels[1].result(fixed[key].model, fixed[key].theta).offset
        ref = panels[1].result(fixed["lcdm"].model, fixed["lcdm"].theta).offset
        if abs(row[0] + delta - ref) > 1e-8:
            raise ValueError("offset sign")
        direction.append([key, *row])

    def cost(k, sigma):
        return profile(panels[1], (fixed[k], free[k]), width, sigma)

    def loss(sigma):
        return cost("cpl", sigma)[0] - cost("lcdm", sigma)[0] + 4

    tipping = brentq(loss, 0.0, 0.06, xtol=1e-8)
    rows = []
    for tau in sorted(
        [
            0.0,
            0.0025,
            0.005,
            0.0075,
            0.01,
            0.0125,
            0.015,
            0.02,
            0.025,
            0.03,
            0.04,
            0.05,
            0.1,
            tipping,
        ]
    ):
        base = cost("lcdm", tau)[0]
        for k in PROBES:
            chi, *rest = cost(k, tau)
            if tau == 0 and abs(chi - fixed[k].chi) > 1e-5:
                raise ValueError("tau zero")
            score = chi - base + fixed[k].score - fixed[k].chi - 4
            rows.append([tau, int(tau == tipping), k, chi, chi - base, score, *rest])
    write(
        args.out / "projection.csv",
        "model equivalent_step shape_norm2 step_norm2 residual_norm2 fraction",
        direction,
    )
    write(
        args.out / "allowance.csv",
        "extra_sigma_mag cpl_tie model chi2 above_lcdm delta_Q offset penalty sn clocks bao",
        rows,
    )
    print(tipping, flush=True)


if __name__ == "__main__":
    main()
