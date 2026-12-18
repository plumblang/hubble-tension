"""Repeat the conditional scalar reconstruction and growth tests for the unstable extrapolator."""

import numpy as np
from scipy.integrate import solve_ivp

from chain_test import PREFIX, replace
from completion import fields
from design import QUINTIC
from joint import Bench, check, load_results, ratio
from releases import options, write
from tracers import wiggle_cov

# isort: split
from growth import (
    BOSS,
    COORDS,
    LRG,
    QSO,
    START,
    Background,
    quasar,
    solutions,
    stability,
    test,
)
from physics import canonical, minimum, rates


def wiggle_growth(bg, ini, f, norm, data):
    z, y, cov = data
    zall = np.unique(np.r_[z, COORDS])

    # Independent integration in the smooth, subhorizon approximation.
    def rhs(n, t):
        g, h = t
        _, om, s = bg.coefficients(n)[:3]
        return h, 1.5 * om * g - (2 - s) * h

    u = solve_ivp(
        rhs,
        (START, 0.0),
        (1.0, ini),
        t_eval=-np.log1p(zall[::-1]),
        rtol=1.0e-10,
        atol=1.0e-12,
        method="DOP853",
    )
    if not u.success:
        raise ValueError(u.message)
    deriv = u.y[1, ::-1] / u.y[0, -1]
    gap = max(abs(deriv[np.searchsorted(zall, COORDS)] - f))
    if gap > 1e-6:
        raise ValueError("growth disagreement")
    pred = deriv[np.searchsorted(zall, z)]
    r, I = bg.r.model.evaluate(z, bg.r.theta)
    # Marginalize the acoustic parameter. Use within-WiggleZ covariances
    # for all three ratios and all three RSD amplitudes together.
    cov = cov[3:, 3:]
    d = I / r - y[3:6]
    g = norm[0] * pred - y[6:]
    adjust = cov[3:, :3] @ np.linalg.inv(cov[:3, :3])
    c = cov[3:, 3:] - adjust @ cov[:3, 3:]
    v = g - adjust @ d
    base = d @ np.linalg.solve(cov[:3, :3], d)
    extra = v @ np.linalg.solve(c, v)
    joint = np.r_[d, g] @ np.linalg.solve(cov, np.r_[d, g])
    if abs(joint - base - extra) > 1e-7:
        raise ValueError("conditional covariance")
    other = v @ np.linalg.solve(c + norm[1] ** 2 * np.outer(pred, pred), v)
    return [bg.tag, ini, *norm[:2], *pred * norm[0], base, extra, joint, other, gap]


def cases(b):
    s = "des_step"
    rows = []
    selected = []
    for key in ("table", "chain"):
        if key == "chain":
            replace(b)
        tag = ("" if key == "table" else PREFIX) + "expanded"
        panel = b.panel(s, tag)
        fit = load_results(b.args.out, s, tag, panel)
        r = fit[QUINTIC]
        for rule in ("fixed", "dust025", "dust030"):
            dust = {"fixed": 0.3, "dust025": 0.25, "dust030": 0.30}[rule]
            if rule == "fixed":
                point, slack = r, ""
            else:
                # Use the same 0.001 margin on the allowed dust fraction as
                # for the independent two-term stress test.
                point, slack = canonical(panel, r, dust + 0.001, 32)
            label = key + "_" + rule
            check(panel, point)
            z = np.linspace(0, 2.5, 10001)
            v = rates(point.model, point.theta, z)
            cap = minimum(point.model, point.theta, z, v)
            m2 = ""
            if rule != "fixed":
                bg = Background(label, point, dust)
                m2 = min(bg.coefficients(-np.log1p(z))[:, 5])
                selected.append(bg)
                if cap[2] <= dust:
                    raise ValueError("kinetic sign")
            rows.append(
                [
                    label,
                    dust,
                    point.chi - r.chi,
                    point.chi - fit["lcdm"].chi,
                    ratio(point.model, point.theta),
                    point.offset,
                    point.amp[0],
                    *cap,
                    slack,
                    m2,
                    *[format(t, ".17g") for t in point.theta],
                ]
            )
    write(
        b.args.out / "quintic_matter.csv",
        "case dust cost delta_reference R step amplitude min_density z_density min_kinetic z_kinetic slack min_mass2 h a b c d e",
        rows,
    )
    return selected


def run(b):
    data = wiggle_cov(b.args)
    blocks = {k: b.study.lib.block(k) for k in (BOSS, LRG, QSO)}
    wiggle, other, regular = [], [], []
    main = fields(b)
    cases_for_stability = cases(b)
    for bg in [*main, *cases_for_stability]:
        smooth = None
        for mode, ini, _D, f, _u in solutions(bg):
            if mode == 0:
                norm = test(bg, f, blocks)
                wiggle.append(wiggle_growth(bg, ini, f, norm, data))
                if bg.tag.startswith(("table", "chain")):
                    other.append([bg.tag, ini, *norm, *quasar(bg, f, blocks, norm)])
            if mode != 0 and ini == 1:
                if smooth is None:
                    raise ValueError("missing zero-mode reference")
                regular.append([bg.tag, mode, max(abs(f / smooth - 1.0))])
            if mode == 0 and ini == 1:
                smooth = f
            if mode == 0 and ini == 1.5 and bg.tag in {v.tag for v in main}:
                break
    write(
        b.args.out / "wiggle_growth.csv",
        "completion initial amp sigma fs044 fs060 fs073 geometry conditional joint with_amp integration_gap",
        wiggle,
    )
    write(
        b.args.out / "quintic_growth.csv",
        "completion initial amplitude sigma boss boss_residual qso qso_residual lrg lrg_residual f_sigma8 shift observed conditional_sd normalization_sd pull",
        other,
    )
    write(b.args.out / "quintic_modes.csv", "completion k max_change", regular)
    responses = []
    for bg in cases_for_stability:
        for k in [0.001, 0.01]:
            a = stability(bg, k)
            ref = stability(bg, k, 16385, 1e-10)
            gap = max(abs(np.array(a[4::2]) / np.array(ref[4::2]) - 1))
            if gap > 1e-5:
                raise ValueError("mode convergence")
            responses.append([*ref, gap])
    write(
        b.args.out / "quintic_response.csv",
        "completion k negative_duration max_field end_field max_matter end_matter mesh_gap",
        responses,
    )


if __name__ == "__main__":
    run(Bench(options()))
