"""Reconstruct two DR16Q figures and test the uniform-density assumption."""

import numpy as np
import pymupdf
from scipy.integrate import cumulative_simpson
from scipy.optimize import brentq, minimize_scalar

from continuation import radial
from figure_inputs import QUASARS, paper
from local_summary import candidates
from releases import DH, DM, LOW, MODELS, basis, options, pick, unified, write

WIDTH = 0.1
START = np.arange(3, 12) / 10
FID = 0.315
CENTRES = (np.arange(2, 20) + 0.5) / 10
PAIR = np.array([LOW, 1.49])


def read(a):
    with pymupdf.open(paper(a, QUASARS)) as d:
        density = d[2].get_drawings()
        width = d[3].get_drawings()
    xt = np.array([q["rect"].x0 for q in width[:4]])
    yt = np.array([q["rect"].y0 for q in width[4:8]])
    if not (
        np.allclose(xt, [208.307, 272.483, 336.661, 400.837])
        and np.allclose(yt, [291.298, 245.025, 198.752, 152.477])
    ):
        raise ValueError("figure 5 ticks")

    def red(x):
        return 0.4 + 0.6 * (x - xt[0]) / np.ptp(xt)

    def ratio(y):
        return 1 + 0.6 * (yt[-1] - y) / np.ptp(yt)

    values = []
    for i, z in enumerate(START):
        lower, upper, point = [
            width[j]["rect"] for j in (11 + 2 * i, 12 + 2 * i, 29 + i)
        ]
        x, y = lower.x0, lower.y0
        if (
            max(
                abs(red(x) - z),
                abs(upper.y1 - y),
                abs(x - (point.x0 + point.x1) / 2),
                abs(y - (point.y0 + point.y1) / 2),
            )
            > 0.01
        ):
            raise ValueError(("figure 5 point", z))
        lines = []
        for path in width[8:11]:
            xv, yv = np.array([list(k[1]) for k in path["items"]]).T
            lines.append(ratio(np.interp(x, xv, yv)))
        values.append([z, ratio(y), (ratio(upper.y0) - ratio(lower.y1)) / 2, *lines])
    x0, y0, xf, yf = density[13]["rect"]
    if not np.allclose([x0, y0, xf, yf], [86.002, 105.405, 276.334, 206.227]):
        raise ValueError("figure 3 axes")
    markers = []
    for i, z in enumerate(CENTRES):
        rec = density[16 + i]["rect"]
        arms = density[15]["items"][34 - 2 * i : 36 - 2 * i]
        l, h = sorted(p.y for arm in arms for p in arm[1:])[::3]
        x, y = (rec.x0 + rec.x1) / 2, (rec.y0 + rec.y1) / 2
        if abs(2.1 * (x - x0) / (xf - x0) - z) > 0.0001 or abs(y - (l + h) / 2) > 0.008:
            raise ValueError(("figure 3 point", z))
        markers.append([z, 1 + 6 * (yf - y) / (yf - y0), 3 * (h - l) / (yf - y0)])
    return np.array(values), np.array(markers)


def exact(omega, z):
    z = np.atleast_1d(z)
    return (
        np.log1p(z) ** 3
        if omega is None
        else MODELS["lcdm"].evaluate(z, [70, omega])[1] ** 3
    )


def reference(omega):
    v = exact(omega, np.r_[START, START + WIDTH]).reshape(2, -1)
    target = 2 * v[1] - v[0]
    return np.array(
        [
            brentq(
                lambda r, zi=zi, y=y: exact(omega, zi + WIDTH * (1 + r))[0] - y,
                0.1,
                1.5,
            )
            for zi, y in zip(START, target, strict=True)
        ]
    )


def reproduce(a, data):
    def merit(om):
        return np.sum(((reference(om) - data[:, 1]) / data[:, 2]) ** 2)

    result = minimize_scalar(
        merit, bounds=(0.00001, 1), method="bounded", options={"xatol": 1e-10}
    )
    if not result.success:
        raise ValueError("failed profile")

    def cost(om):
        return merit(om) - result.fun - 1

    rows = []
    for k, om, expected, j in [
        ("coast", None, 1.094, 4),
        ("table", 0.22, 0.827, 5),
        ("eds", 1, 4.513, 3),
    ]:
        gap = max(abs(reference(om) - data[:, j]))
        rows.append([k, "" if om is None else om, merit(om), expected, gap, "", ""])
    rows.append(
        [
            "profile",
            result.x,
            result.fun,
            "",
            "",
            "" if cost(0) < 0 else brentq(cost, 0, result.x),
            brentq(cost, result.x, 1),
        ]
    )
    write(
        a.out / "equal_reference.csv",
        "law omega diagonal printed max_curve_difference lower upper",
        rows,
    )


def observed(a, data, markers):
    d, *_ = basis(a)
    b = pick(d, (LOW, DM), (LOW, DH)).with_block(
        pick(unified(a)["narrow"], (1.49, DM), (1.49, DH))
    )
    # Interpolate the *reported fiducial density*. Testing this with actual
    # object counts would require the same mask, selection and box windows.
    r, I = MODELS["lcdm"].evaluate(PAIR, [70, FID])
    y, s = markers[:, 1:].T
    low = np.searchsorted(CENTRES, PAIR) - 1
    u = (PAIR - CENTRES[low]) / WIDTH
    weights = np.zeros((2, len(y)))
    weights[[0, 1], low] = 1 - u
    weights[[0, 1], low + 1] = u
    point = weights @ y
    var = np.sum((weights * s) ** 2, axis=1)
    proxy = point * I**2 * r

    # Constant effective n: D_M^2/H times n determines counts per z.
    def invert(n, b):
        ml, hl, mh, hh = b
        c = n * I**2 * r
        ratio = c[1] / c[0] * (ml / mh) ** 2
        return np.array([ratio, hh / hl, ratio / (hh / hl)])

    z = invert(point, b.y)
    errors = []
    cov = np.zeros((6, 6))
    cov[:2, :2] = np.diag(var)
    cov[2:, 2:] = b.cov
    # d ln R, d ln R_radial, d ln(n_hi/n_lo)
    J = (
        np.array([[-1, 1, 2, 0, -2, 0], [0, 0, 0, -1, 0, 1], [-1, 1, 2, 1, -2, -1]])
        / np.r_[point, b.y]
    )
    for name, mat in [
        ("diagonal_fig3", cov),
        ("fixed_fig3", np.pad(b.cov, ((2, 0), (2, 0)))),
    ]:
        errors.append(
            [
                name,
                *PAIR,
                *point,
                *proxy,
                *b.y,
                *z,
                *np.sqrt(np.diag(J @ mat @ J.T)) * z,
            ]
        )
    write(
        a.out / "equal_rates.csv",
        "errors low high nlow nhigh proxy_low proxy_high ml hl mh hh R_uniform R_radial required_nh_over_nl s_R_uniform s_R_radial s_required",
        errors,
    )
    write(a.out / "equal_boxes.csv", "z ratio span EdS coasting lcdm022", data)
    write(a.out / "equal_densities.csv", "z nfid arm", markers)
    return proxy


# Uniform spacing gives the box starts and z+0.1 boundaries exactly.
GRID = np.arange(6001) / 4000


def panel(m, t, data, density, proxy):
    r = radial(m, t, GRID)
    i = cumulative_simpson(r, x=GRID, initial=0)
    V = i**3
    x = START + WIDTH
    ends = x + WIDTH * data[:, 1]
    y, s = data[:, 1:3].T

    def predicted(cdf):
        total = 2 * np.interp(x, GRID, cdf) - np.interp(START, GRID, cdf)
        if np.any(total >= cdf[-1]):
            raise ValueError("box truncation")
        return (np.interp(total, cdf, GRID) - x) / WIDTH

    R = predicted(V)
    # Independent model integration at all endpoints of the predicted boxes.
    v0, v1, v2, v3 = (
        m.evaluate(np.r_[START, x, x + WIDTH * R, ends], t)[1].reshape(4, -1) ** 3
    )
    mismatch = np.max(abs((v2 - v1) / (v1 - v0) - 1))
    if mismatch > 1.0e-6:
        raise ValueError(("volume", m.label, mismatch))

    # n(z) proportional to exp(gamma*z). Same drift across the full range.
    def trend(gamma):
        c = cumulative_simpson(3 * i**2 * r * np.exp(gamma * GRID), x=GRID, initial=0)
        return predicted(c)

    q = sum(((R - y) / s) ** 2)

    def loss(gamma):
        return sum(((trend(gamma) - y) / s) ** 2)

    result = minimize_scalar(loss, bounds=(-1, 1), method="bounded")
    if not result.success or abs(q - loss(0)) > 2.0e-6 or result.fun > q + 1.0e-7:
        raise ValueError("drift profile")
    shape = trend(result.x)
    # For the exact observed equal-count endpoints, the ratio required
    # between the two volume-weighted selected densities in each box pair.
    required = (v1 - v0) / (v3 - v1)
    # Fiducial central densities remapped as if point values, and their
    # matching volume element for a possible future genuinely uniform sample.
    z = np.r_[CENTRES, PAIR]
    rr, ii = m.evaluate(z, t)
    ref, ifi = MODELS["lcdm"].evaluate(CENTRES, [70, FID])
    unit = ii**2 * rr
    n = density[:, 1] * ref * ifi**2 / unit[:-2]
    tilt = proxy[1] / proxy[0] * unit[-2] / unit[-1]
    return (
        np.array([q, result.x, result.fun, max(abs((R - y) / s)), tilt, mismatch]),
        R,
        shape,
        required,
        n,
        unit,
    )


def run(a):
    data, density = read(a)
    reproduce(a, data)
    proxy = observed(a, data, density)
    items = list(candidates(a))
    inputs = [panel(MODELS[k], t, data, density, proxy) for _, _, k, t, _ in items]
    refs = {
        s: q
        for (law, s, k, *_), q in zip(items, inputs, strict=True)
        if law == "continued" and k == "lcdm"
    }
    rows, examples, volume = [], [], []
    for (law, s, k, *_), (summary, R, shape, required, n, unit) in zip(
        items, inputs, strict=True
    ):
        _, reference, _, _, _, std = refs[s]
        # Pointwise selection function that exactly matches LCDM counts
        # in another model, normalized at the first requested redshift.
        mimic = (std / unit) / (std[-2] / unit[-2])
        i = max(abs(mimic[:18] - 1))
        d = max(abs(R - reference) / data[:, 2])
        rows.append([law, s, k, *summary, d, i, mimic[-1], *required])
        for j, z in enumerate(CENTRES):
            examples.append([law, s, k, z, n[j], mimic[j]])
        for j, z in enumerate(START):
            volume.append([law, s, k, z, R[j], shape[j], required[j]])
    write(
        a.out / "equal_widths.csv",
        "law sample model box_start uniform adjusted required_density_ratio",
        volume,
    )
    write(
        a.out / "equal_profiles.csv",
        "law sample model diagonal tilt adjusted largest_pull pair_nh_over_nl max_volume_error max_sigma_vs_lcdm max_change_vs_lcdm nh_vs_lcdm "
        + " ".join(f"n{i}" for i in range(3, 12)),
        rows,
    )
    write(
        a.out / "equal_examples.csv",
        "law sample model centre n_if_point selection_vs_lcdm",
        examples,
    )


if __name__ == "__main__":
    run(options())
