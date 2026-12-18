"""Separate low-z velocity reductions. The row list is not a joint likelihood."""

import re
from fractions import Fraction
from functools import lru_cache

import pymupdf

from pv_inputs import PINS, papers
from releases import Library, options, write

# Columns are name, primary source/PDF page, parent sample(s), z, f sigma8,
# lower and upper error magnitudes, additional quoted width, z convention,
# transfer issues. No re-fitting of the distance or velocity reductions here.
DATA = [
    (
        "johnson",
        "1404.3799v2",
        20,
        "6df_sne",
        0,
        0.418,
        0.065,
        0.065,
        0,
        "paper",
        "combined",
    ),
    (
        "howlett",
        "1706.05130v1",
        1,
        "2mtf",
        0,
        0.510,
        0.080,
        0.090,
        0,
        "paper",
        "velocity_power",
    ),
    (
        "huterer",
        "1611.09862v2",
        1,
        "6df_sne",
        0.020,
        0.428,
        0.045,
        0.048,
        0,
        "paper",
        "field",
    ),
    (
        "nusser",
        "1703.05324v2",
        1,
        "cf3_2mrs",
        0.027,
        0.4,
        0.08,
        0.08,
        0,
        "proxy",
        "omega055_sigma8",
    ),
    (
        "qin",
        "1906.02874v1",
        1,
        "2mtf_6df",
        0.030,
        0.404,
        0.081,
        0.082,
        0,
        "paper",
        "momentum_power",
    ),
    (
        "dupuy",
        "1901.03530v2",
        1,
        "cf3",
        0.028,
        0.430,
        0.030,
        0.030,
        0.110,
        "proxy",
        "cosmic_separate",
    ),
    (
        "adams",
        "2004.06399v1",
        1,
        "6df",
        0.045,
        0.384,
        0.052,
        0.052,
        0.061,
        "proxy",
        "sys_separate",
    ),
    (
        "turner",
        "2207.03707v2",
        1,
        "6df",
        0.045,
        0.358,
        0.075,
        0.075,
        0,
        "proxy",
        "correlations",
    ),
    (
        "courtois",
        "2211.16390v4",
        1,
        "cf4",
        0.051,
        0.38,
        0.04,
        0.04,
        0,
        "proxy",
        "ungrouped_obs_only",
    ),
    (
        "achitouv",
        "1606.03092v2",
        1,
        "6df",
        0.052,
        0.42,
        0.06,
        0.06,
        0,
        "proxy",
        "galaxies",
    ),
    ("blake", "1801.04969v2", 1, "6df", 0.060, 0.38, 0.12, 0.12, 0, "paper", "power"),
    (
        "lyall",
        "2407.18684v1",
        1,
        "6df_sdss",
        0.073,
        0.329,
        0.083,
        0.081,
        0,
        "paper",
        "correlations",
    ),
    (
        "lai",
        "2209.04166v2",
        1,
        "sdss",
        0.073,
        0.405,
        0.071,
        0.076,
        0.009,
        "paper",
        "sys_separate",
    ),
    (
        "desi_ps",
        "2512.03231v2",
        1,
        "desi_pv",
        0.070,
        0.440,
        0.096,
        0.080,
        0,
        "paper",
        "power",
    ),
    (
        "desi_ml",
        "2512.03229v2",
        3,
        "desi_pv",
        0.070,
        0.483,
        0.043,
        0.080,
        0.018,
        "paper",
        "sys_separate",
    ),
    (
        "desi_cf",
        "2512.03230v2",
        1,
        "desi_pv",
        0.070,
        0.391,
        0.081,
        0.080,
        0,
        "paper",
        "correlations",
    ),
    (
        "desi",
        "2512.03230v2",
        1,
        "desi_pv",
        0.070,
        0.4497,
        0.0548,
        0.0548,
        0,
        "paper",
        "combined",
    ),
    (
        "adams_prior",
        "1706.05205v2",
        1,
        "6df",
        0,
        0.424,
        0.064,
        0.067,
        0,
        "paper",
        "density_velocity",
    ),
    (
        "said",
        "2007.04993v1",
        1,
        "6df_sdss_2mpp",
        0.035,
        0.338,
        0.027,
        0.027,
        0,
        "paper",
        "field",
    ),
    ("voids", "1606.03092v2", 1, "6df", 0.052, 0.39, 0.11, 0.11, 0, "proxy", "voids"),
    (
        "cf4_group",
        "2211.16390v4",
        1,
        "cf4",
        0.051,
        0.36,
        0.05,
        0.05,
        0,
        "proxy",
        "grouped_obs_only",
    ),
    (
        "cf4_sne",
        "2211.16390v4",
        1,
        "cf4_sne",
        0.051,
        0.30,
        0.06,
        0.06,
        0,
        "proxy",
        "sne_obs_only",
    ),
]
for subset, z, raw, alt in (
    ("cf4_w", 0.017, (0.414, 0.021), (0.413, 0.021)),
    ("cf4_i", 0.022, (0.413, 0.022), (0.410, 0.022)),
    ("pp", 0.026, (0.440, 0.027), (0.425, 0.028)),
    ("sdss", 0.037, (0.412, 0.016), (0.373, 0.015)),
    ("6df", 0.035, (0.379, 0.016), (0.301, 0.015)),
):
    for label, (value, width) in zip(("linear", "quadratic"), (raw, alt), strict=True):
        DATA.append(
            (
                "stiskalek_" + subset + "_" + label,
                "2509.20235v2",
                8,
                subset + "_2mpp",
                z,
                value,
                width,
                width,
                0,
                "mean",
                label,
            )
        )

# Also pin the secondary compilation (Turner et al. Table 3). Never average
# these with the primary rows or use the entries to tighten their errors.
COMPILED = {
    "johnson": (0, 0.418, 0.055, 0.055),
    "qin": (0.028, 0.404, 0.081, 0.082),
    "dupuy": (0.028, 0.430, 0.140, 0.140),
    "turner": (0.045, 0.325, 0.075, 0.075),
    "desi_ps": (0.070, 0.443, 0.070, 0.113),
    "desi_ml": (0.070, 0.482, 0.044, 0.067),
    "desi": (0.070, 0.450, 0.055, 0.055),
}


def run(args):
    raw = {k: p for k, p, _ in papers(args)}
    if set(PINS) != {r[1] for r in DATA}:
        raise ValueError("uncatalogued data")

    @lru_cache(None)
    def values(source, page):
        with pymupdf.open(raw[source], filetype="pdf") as doc:
            return {
                float(x)
                for x in re.findall(r"[0-9]+\.[0-9]+", doc[page - 1].get_text())
            }

    lib = Library(args.std)
    obs = lib.data("said_2020_growth.table.json")["rows"][0]
    cov = lib.data("said_2020_growth.cov.json")
    axes = lib.data("said_2020_growth.axes.json")["items"][0]
    rows = []
    for j, row in enumerate(DATA):
        k, src, page, _parent, z, y, l, u, b, _convention, _method = row
        need = {y, l, u, b} - {0}
        if k == "nusser":
            need = {0.32, 0.48}
        if k == "said" and (
            [
                float(obs["values"]["value"]),
                Fraction(cov["entries"][0][0]),
                float(axes["coordinate"].split("=")[-1]),
            ]
            != [y, Fraction(str(l)) ** 2, z]
            or obs["label"] != axes["id"]
            or cov["labels"] != [obs["label"]]
        ):
            raise ValueError("Said module")
        missing = need - values(src, page)
        if missing:
            raise ValueError((k, src, page, missing))
        comparison = [""] * 4
        if j < 17:
            comparison = COMPILED.get(k, (z, y, l, u))
            missing = set(comparison) - values("2512.03230v2", 17)
            if missing:
                raise ValueError(("Table 3", k, missing))
        rows.append([*row, *comparison])
    write(
        args.out / "pv_data.csv",
        "source paper page parents z y lower upper extra z_type method table_z table_y table_lower table_upper",
        rows,
    )


if __name__ == "__main__":
    run(options())
