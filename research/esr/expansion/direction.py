"""A specified counterexample to identification by the finite point operators."""

import csv

import numpy as np
from scipy.integrate import quad

from observations import K, options, write
from histories import Model
from search import Study

LEFT, MID, RIGHT = 2.08, 2.2, 2.26
AREA = 0.014


def pulse(t):
    return 231 / 200 * (1 - (2 * t - 1) ** 10) ** 2


def shape(z):
    a, b = MID - LEFT, RIGHT - MID
    if LEFT < z < MID:
        return AREA / a * pulse((z - LEFT) / a)
    if MID < z < RIGHT:
        return -AREA / b * pulse((z - MID) / b)
    return 0.0


def check(study):
    out = study.args.out
    with (out / "fits" / "des.csv").open() as f:
        (fit,) = [r for r in csv.DictReader(f) if r["model"] == "lcdm"]
    h, om = float(fit["h"]), float(fit["p1"])
    if not 65 < h < 70 or not 0.29 < om < 0.33:
        raise ValueError("outside proof box")
    observed = {
        "Dovekie": study.sn["des"].z,
        "Pantheon+": study.sn["ladder"].z,
        "CC15": study.cc.z,
        "more_clocks": study.extra.z,
        "DESI": study.bao.z,
    }
    gaps = []
    for key, z in observed.items():
        inside = (LEFT < z) & (z < RIGHT)
        if inside.any():
            raise ValueError("point inside compensated interval", key)
        gaps.append(
            [
                key,
                len(z),
                max(z[z <= LEFT]),
                min(z[z >= RIGHT]) if max(z) >= RIGHT else "",
                int(inside.sum()),
            ]
        )
    write(out / "gaps.csv", "sample count last_before first_after covered", gaps)
    rows = []
    for sign in [-1, 0, 1]:

        def r(z):
            return 1 / np.sqrt(1 + om * ((1 + z) ** 3 - 1)) + sign * shape(z)

        def integral(hi, elapsed=False):
            return quad(
                lambda z: r(z) / ((1 + z) if elapsed else 1),
                1.8,
                hi,
                points=[x for x in [LEFT, MID, RIGHT] if x < hi],
                epsabs=1e-13,
                epsrel=1e-13,
            )[0]

        unchanged = (
            integral(2.33) - np.diff(Model("lcdm").evaluate([1.8, 2.33], [h, om])[1])[0]
        )
        age = K / h * integral(MID, True)
        if abs(unchanged) > 1e-12:
            raise ValueError("distance changed")
        grid = np.linspace(LEFT, RIGHT, 2001)
        H = np.asarray([h / r(z) for z in grid])
        rows.append(
            [
                sign,
                h,
                om,
                age,
                unchanged,
                h / r(2.14),
                h / r(2.23),
                H.min(),
                H.max(),
                int(np.all(np.diff(H) >= 0)),
            ]
        )
    write(
        out / "direction.csv",
        "sign H0 Omega_m dt_Gyr integral_error_233 H214 H223 min_H max_H increasing",
        rows,
    )
    return rows


if __name__ == "__main__":
    print(check(Study(options())))
