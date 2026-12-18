"""Volume and angular BAO at the same printed redshifts, before and after reconstruction."""

import numpy as np
from scipy.stats import norm

from direct import fieller, limits
from lightcone import distance
from peaks import OM
from releases import MODELS, options, paper, require, write
from tracers import dr1_angular

# isort: split
from observations import get_data, read_sn

Z = (0.71, 1.49)
K = norm.ppf(1 - 0.05 / 4)
# Rounding in the last digit matters only for the interpretation of effective z.
ORIGINAL = (0.706, 1.491)


def volumes(args, z=Z):
    txt = paper(args, "2404.03000v1", [46])
    main = paper(args, "2404.03000v1", [54])
    require(main, ["15.90", "0.20", "26.07", "0.67"])
    if "Table 18." not in main or "Table 15." not in txt:
        raise ValueError("published DR1 volumes")
    for reduction, values, errors in [
        ("Pre", [0.9505, 0.9967], [0.0191, 0.0229]),
        ("Post", [0.9661, 1.0015], [0.0117, 0.0256]),
    ]:
        for name, v, e in zip(("LRG2", "QSO"), values, errors, strict=True):
            if f"{reduction}\n{v:.4f} ± {e:.4f}" not in "\n".join(
                txt.split(name + "\n")[1 if reduction == "Post" else 2].splitlines()[:3]
            ):
                raise ValueError("isotropic statistic")
        r, d = MODELS["lcdm"].evaluate(z, np.array([70.0, OM]))
        fid = np.cbrt(np.array(z) * r * d**2)
        yield reduction.lower(), fid * values, fid * errors
    yield "final", np.array([15.90, 26.07]), np.array([0.20, 0.67])


def interval(y, sd):
    return np.r_[y[1] / y[0], fieller(y[::-1], np.diag(sd[::-1] ** 2), K * K, rho=-1)]


def angular(args):
    for w in (0.315, 0.307, 0.323):
        for name, g in dr1_angular(args, w):
            i = [1, -1]
            if not np.array_equal(g.z[i], Z):
                raise ValueError("angular bins")
            vals = interval(g.y[i], np.sqrt(np.diag(g.cov)[i]))
            yield "angular_" + name + "_" + str(int(w * 1000)), vals
    get_data(args)
    sn = read_sn(args.cache)["pp"]
    for free in (False, True):
        q = distance(sn, Z, 0.32, free)
        bounds = np.exp(
            q.y + np.array([-1, 1]) * K * q.sigma - [q.bias_max, q.bias_min]
        )
        yield ("pp_free" if free else "pp"), np.r_[np.exp(q.y), bounds]


def shift(d, z):
    # Optional check if the volume estimates report more significant figures
    # in z than the angular ones. Flatness and a [0,2] slope cap are extra.
    r = np.array(z) / np.array(Z)
    s = (1 + np.array(Z)) / (1 + np.array(z))
    low, high = r * np.minimum(1, s), r * np.maximum(1, s)
    return d[1:] * np.array([low[1] / high[0], high[1] / low[0]])


def run(args):
    rows = []
    distances = list(angular(args))
    shifted = {v: interval(y, sd) for v, y, sd in volumes(args, ORIGINAL)}
    for v, y, sd in volumes(args):
        volume = interval(y, sd)
        for label, d in distances:
            t = Z[0] / Z[1] * volume**3 / d[[0, 2, 1]] ** 2
            more = (
                ORIGINAL[0]
                / ORIGINAL[1]
                * shifted[v][1:] ** 3
                / shift(d, ORIGINAL)[::-1] ** 2
            )
            rows.append(
                [
                    v,
                    label,
                    *volume,
                    *d,
                    *t,
                    *(t[1:] * limits(Z)),
                    *(more * limits(ORIGINAL)),
                ]
            )
    write(
        args.out / "isotropic.csv",
        "volume transverse V V_lo V_hi D D_lo D_hi R R_lo R_hi target_lo target_hi shifted_lo shifted_hi",
        rows,
    )


if __name__ == "__main__":
    run(options())
