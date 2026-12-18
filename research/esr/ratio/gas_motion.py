"""Keep the Perseus reduction fixed. Stress its mapping to a background redshift."""

from dataclasses import replace
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq, minimize_scalar

from cluster_fit import table
from gas_data import gas, pages
from gas_fraction import Model, observables
from gas_refit import FAMILY, LIMIT, MODES
from menu_summary import snapshot
from releases import MODELS, options, write

# isort: split
from observations import C


def anchors(a):
    M = pages(a, "2006.07631v1", 14).split("SCGS all\n")[1].splitlines()
    if M[:4] != ["SCGS E+S0", "N", "286", "212"] or M[4] != "¯z" or M[13] != "¯zc":
        raise ValueError("redshift convention")
    out = {"release": (0.0179, "")}
    for code, j in [
        ("all_sun", 5),
        ("early_sun", 6),
        ("all_cmb", 14),
        ("early_cmb", 15),
    ]:
        out[code] = tuple(map(float, M[j].split(" ± ")))
    K = pages(a, "2403.19307v1", 6).split("cluster center (z =\n")
    if len(K) != 2:
        raise ValueError("cluster redshift")
    out["center"] = (float(K[1].split(")")[0]), "")
    return out


def inputs(a):
    first = {
        k: t
        for phase, s, k, t, _ in snapshot(a)
        if s == "des_step" and phase == "continued" and k in FAMILY
    }
    other = {}
    for row in table(a.out / "gas_refit.csv"):
        if row["sample"] != "des_step":
            continue
        other[row["model"]] = np.array(
            [float(row[k]) for k in ["h", *[f"p{i}" for i in range(1, 13)]] if row[k]]
        )
    if set(first) != set(other) or len(first) != len(FAMILY):
        raise ValueError("histories")
    return {"earlier": first, "refit": other}


def velocity(measured, cosmic):
    a = (1 + measured) ** 2
    b = (1 + cosmic) ** 2
    return C * (a - b) / (a + b)


def corrected(z, v):
    return (1 + z) * np.sqrt((C - v) / (C + v)) - 1


class Perseus:
    def __init__(self, g, k, t):
        self.g = g
        self.idx = g.names.index("perseus")
        self.m = MODELS[k]
        self.t = t
        self.reference = observables(self.m, t, g.z)[1][self.idx]

        self.point = lru_cache(maxsize=1024)(self._point)

    def _point(self, zc, mode):
        z = self.g.z.copy()
        z[self.idx] = zc
        H, D = observables(self.m, self.t, z)
        # Observed redshift enters the X-ray conversion. Only H, D_A
        # and the two evolution terms see the perturbed cosmological z.
        model = Model(self.g, H, D)
        model.g = replace(self.g, z=z)
        return model.profile(mode), D[self.idx] / self.reference


def roots(func, x):
    q = np.array([func(z) for z in x])
    out = [
        brentq(func, a, b, xtol=1.0e-11)
        for a, b, u, v in zip(x[:-1], x[1:], q[:-1], q[1:], strict=True)
        if u * v < 0
    ]
    return out


def run(a):
    g = gas(a)
    data = anchors(a)
    z0 = data["release"][0]
    if z0 != g.z[g.names.index("perseus")]:
        raise ValueError("reference Perseus redshift")
    profiles, grid, limit, band = [], [], [], []
    for stage, history in inputs(a).items():
        ref = Perseus(g, "lcdm", history["lcdm"])
        for k in FAMILY:
            obj = ref if k == "lcdm" else Perseus(g, k, history[k])
            for name, (z, err) in data.items():
                for mode in MODES:
                    f, d = obj.point(z, mode)
                    r, _ = ref.point(z, mode)
                    profiles.append(
                        [
                            stage,
                            k,
                            mode,
                            name,
                            z,
                            err,
                            velocity(z0, z),
                            d,
                            f.cost,
                            r.cost,
                            f.cost - r.cost,
                            f.x[-1],
                            r.x[-1],
                        ]
                    )
            if obj is ref:
                continue

            def difference(z, obj=obj, ref=ref):
                return obj.point(z, "flex")[0].cost - ref.point(z, "flex")[0].cost

            nodes = np.unique(np.r_[np.arange(150, 211) / 10000, z0])
            for z in nodes:
                grid.append(
                    [
                        stage,
                        k,
                        z,
                        velocity(z0, z),
                        obj.point(z, "flex")[1],
                        difference(z),
                    ]
                )
            solutions = roots(lambda z, fn=difference: fn(z) - LIMIT, nodes)
            for i, z in enumerate(solutions):
                limit.append(
                    [
                        stage,
                        k,
                        i + 1,
                        z,
                        obj.point(z, "flex")[1],
                        difference(z),
                        velocity(z0, z),
                        velocity(data["all_cmb"][0], z),
                    ]
                )
            for name in ("release", "all_cmb"):
                z = data[name][0]
                for vmax in (100.0, 300.0, 500.0):
                    a1, a2 = corrected(z, vmax), corrected(z, -vmax)

                    def best(o, sign=1.0, a1=a1, a2=a2, nodes=nodes):
                        def signed(u):
                            v = o(u) if callable(o) else o.point(u, "flex")[0].cost
                            return sign * v

                        scan = np.r_[a1, nodes[(nodes > a1) & (nodes < a2)], a2]
                        opt = [(signed(u), u) for u in scan]
                        j = int(np.argmin([p[0] for p in opt]))
                        result = minimize_scalar(
                            signed,
                            bounds=(
                                scan[max(0, j - 1)],
                                scan[min(len(scan) - 1, j + 1)],
                            ),
                            method="bounded",
                            options={"xatol": 1.0e-11},
                        )
                        if not result.success:
                            raise ValueError("redshift profile")
                        v, u = min(*opt, (result.fun, result.x))
                        return v * sign, u

                    val, zo = best(obj)
                    anchor, zr = best(ref)
                    low, yl = best(difference)
                    high, yh = best(difference, -1.0)
                    band.append(
                        [
                            stage,
                            k,
                            name,
                            z,
                            vmax,
                            low,
                            velocity(z, yl),
                            high,
                            velocity(z, yh),
                            val - anchor,
                            velocity(z, zo),
                            velocity(z, zr),
                        ]
                    )
            print(stage, k, len(solutions), flush=True)
    write(
        a.out / "gas_motion.csv",
        "stage model mode anchor z sigma effective_v distance_factor cost reference delta scatter ref_scatter",
        profiles,
    )
    write(
        a.out / "gas_velocity.csv",
        "stage model z effective_v distance_factor delta",
        grid,
    )
    write(
        a.out / "gas_limits.csv",
        "stage model crossing z distance_factor delta effective_v v_from_cmb",
        limit,
    )
    write(
        a.out / "gas_velocity_band.csv",
        "stage model anchor z bound min_delta min_v max_delta max_v profiled_delta fit_v ref_v",
        band,
    )


if __name__ == "__main__":
    run(options())
