"""What does the compact-relic age slope identify? Separate three reductions."""

import numpy as np
import pymupdf

from continuation import radial
from direct import P95
from figure_inputs import CORN, paper
from local_summary import candidates
from releases import MODELS, options, write

# isort: split
from histories import T, W
from observations import K

# Lisiecki et al. eqs. 6-7, Z and alpha calibration, Appendix A.
Z, A, BETA, ERROR = 0.15, 0.033, -0.33, 0.2
SCALES = {
    "central": (A, A),
    "composition": (0.031, 0.036),
    "reported_systematic": (A * (1 - 8.9 / 85), A * (1 + 10.2 / 85)),
}
# X pixels of the 23 visible squares (not counts or individual objects).
COLUMNS = (
    363,
    499,
    559,
    656,
    716,
    780,
    819,
    850,
    874,
    902,
    917,
    947,
    997,
    1022,
    1072,
    1098,
    1128,
    1179,
    1221,
    1256,
    1322,
    1399,
    1497,
)


def extract(a):
    with pymupdf.open(paper(a, CORN)) as d:
        pix = pymupdf.Pixmap(d, d[4].get_images()[1][0])
        im = np.frombuffer(pix.samples, "uint8").reshape(pix.height, pix.width, pix.n)
    if im.shape != (1050, 2000, 3):
        raise ValueError("CORN Fig. 4")

    def rgb(*c):
        return np.all(im == c, axis=2)

    black = rgb(0, 0, 0)
    xt = np.flatnonzero(black[910:920, :1651].sum(axis=0) > 1)
    yt = np.flatnonzero(black[:, 178:189].sum(axis=1) > 1)
    if not (
        len(xt) == 18
        and len(yt) == 20
        and np.allclose(xt, np.linspace(190, 1650, 18), atol=0.9)
        and np.allclose(yt, np.linspace(30, 907, 20), atol=0.9)
    ):
        raise ValueError(("ticks", xt, yt))

    def z(x):
        return 0.06 + (x - xt[0]) * 0.17 / np.ptp(xt)

    def index(y):
        return 2.25 - (y - yt[0]) * 0.95 / np.ptp(yt)

    both = rgb(15, 42, 146) | rgb(38, 106, 173)
    dark = rgb(51, 51, 51) | both
    markers = []
    for x in COLUMNS:
        rows = np.flatnonzero(dark[180:465, x - 4 : x + 4].sum(axis=1) >= 4) + 180
        l, h = rows[[0, -1]]
        markers.append([x, l, h, z(x), index((l + h) / 2), (index(l) - index(h)) / 2])
    # Midline of the coloured band, not another sample or error estimate.
    tint = rgb(120, 188, 255) | rgb(48, 75, 178) | both
    centres = []
    for x in range(365, 1493):
        p = np.flatnonzero(tint[250:380, x]) + 250
        if len(p) >= 12 and 20 < np.ptp(p) < 90:
            centres.append([z(x), index((p[0] + p[-1]) / 2)])
    if len(centres) != 967:
        raise ValueError(("band columns", len(centres)))
    return markers, np.polyfit(*np.array(centres).T, 1)


def line(z, y, s):
    w = 1 / s**2
    x = z - np.average(z, weights=w)
    m = w @ x**2
    beta = (w * x) @ y / m
    zero = np.average(y - beta * z, weights=w)
    return beta, zero, m**-0.5, np.sum(((y - zero - beta * z) / s) ** 2)


def inverse(beta, sd, q, lo=A, hi=A):
    # Project a Gaussian slope interval onto H>0, conditional on A.
    if not (lo > 0 and hi >= lo and sd > 0 and q >= 0 and beta - sd * np.sqrt(q) < 0):
        raise ValueError("no expanding branch or invalid budget")
    m = -beta
    d = sd * np.sqrt(q)
    factor = K / (1 + Z)
    return factor * lo / (m + d), factor * hi / (m - d) if m > d else np.inf


def points(a):
    markers, band = extract(a)
    write(a.out / "relic_bins.csv", "x top bottom z Dn half_height", markers)
    z, y, s = np.array(markers).T[3:]
    fit = [["eq6", 23, BETA, "", ERROR, ""], ["band", 967, *band, "", ""]]
    for mode, u in (("span", s), ("trim", s - 1.5 * 0.95 / 877), ("equal", s * 0 + 1)):
        slope, intercept, sd, q = line(z, y, u)
        fit.append(
            [
                mode,
                len(z),
                slope,
                intercept,
                sd if mode != "equal" else "",
                q if mode != "equal" else "",
            ]
        )
    for i in range(len(s)):
        keep = np.arange(len(s)) != i
        fit.append([f"omit_{i + 1}", len(s) - 1, *line(z[keep], y[keep], s[keep])])
    write(a.out / "relic_fit.csv", "method n slope intercept slope_error cost", fit)
    rows = []
    for case, beta, sd in [
        ("eq6", BETA, ERROR),
        ("fit_only", BETA, 0.19),
        ("wmap3", -0.34, np.hypot(0.18, 0.08)),
    ]:
        for budget in (1.0, P95):
            for kind, (lo, hi) in SCALES.items():
                rows.append(
                    [
                        case,
                        beta,
                        sd,
                        budget,
                        kind,
                        lo,
                        hi,
                        *inverse(beta, sd, budget, lo, hi),
                        inverse(beta, sd, 0.0)[0],
                        (beta / sd) ** 2,
                    ]
                )
    write(
        a.out / "relic_interval.csv",
        "method beta sigma budget scale A_lo A_hi H_lo H_hi H_central cost_infinite",
        rows,
    )
    return z, y, s


def forecast(m, t, z):
    h = t[0] / m.evaluate([Z], t)[0][0]
    age = (
        K
        * z
        / t[0]
        * (
            (
                radial(m, t, (z[:, None] * T).ravel()).reshape(len(z), -1)
                / (1 + z[:, None] * T)
            )
            @ W
        )
    )
    return h, -K / ((1 + Z) * h), age


def run(a):
    z, y, s = points(a)
    rows = []
    for law, sample, k, t, _ in candidates(a):
        h, b, age = forecast(MODELS[k], t, z)
        a_fit = BETA / b
        trial = np.clip(a_fit, *SCALES["reported_systematic"])
        yt = y + A * age
        intercept = np.average(yt, weights=s**-2)
        q = np.sum(((yt - intercept) / s) ** 2)
        rows.append(
            [
                law,
                sample,
                k,
                h,
                A * b,
                ((A * b - BETA) / ERROR) ** 2,
                a_fit,
                trial,
                ((trial * b - BETA) / ERROR) ** 2,
                -A * line(z, age, s)[0],
                intercept,
                q,
                age[-1] - age[0],
            ]
        )
    write(
        a.out / "relic.csv",
        "law sample model H beta cost A_match A_profile cost_profile slope_bins zero_bins cost_bins duration",
        rows,
    )


if __name__ == "__main__":
    run(options())
