"""Measure a scale-free curvature of H^2 versus (1+z)^3, with no SN calibration."""

from itertools import combinations

import numpy as np
from scipy.optimize import brentq, least_squares
from scipy.stats import chi2

from fitting import Rulers
from monotone import forms, MixedPool
from observations import options, write
from radial import endpoints
from search import Study, PANELS

HISTORY = forms()["p2_17"]
BOUNDS = ([0.01, 0.0], [0.95, 50.0])


class Data:
    def __init__(self, study):
        self.cc = study.cc
        self.radial = study.bao.subset(study.bao.role == "bao.d_h_over_r_d")
        self.blocks = {}
        self.sn = {}
        for key in ("des", "des_step"):
            p = study.panel(PANELS[key])
            self.sn[key] = p.sn
            self.blocks[key] = self.photometry(p.sn)
        for key, b in (("radial", self.radial), ("geometry", study.bao)):
            self.blocks[key] = self.geometry(Rulers(b))
        self.blocks["clocks"] = self.chronometers()

    @staticmethod
    def photometry(sn):
        fn = MixedPool(sn.z).at(HISTORY)

        def score(t):
            _, d, _, dd = fn(t)
            u, j, beta = sn.transform(t, d, dd)
            return u - sn.yw, j[:, 1:], beta

        return score

    @staticmethod
    def geometry(bao):
        fn = MixedPool(bao.z).at(HISTORY)

        def score(t):
            g, dg = bao.prediction(*fn(t))
            v, j, amp = bao.profile(g, dg, bao.yw)
            if amp[0] <= 0:
                raise ValueError("negative scale")
            return v - bao.yw, j[:, 1:], amp

        return score

    def chronometers(self):
        b = self.cc
        x = 1 + b.z
        matrix = np.column_stack([x**3 - 1, b.z / x])
        w = b.W @ b.y

        def score(t):
            E = np.sqrt(1 + matrix @ t[1:])
            u = b.W @ E
            j = b.W @ (0.5 * matrix / E[:, None])
            scale = u @ w / (u @ u)
            grad = (w - 2 * scale * u) @ j / (u @ u)
            if scale <= 0:
                raise ValueError("nonpositive clock normalization")
            return scale * u - w, scale * j + np.outer(u, grad), [scale]

        return score

    def profile(self, keys):
        def fit(fixed=None):
            def loss(theta):
                t = (
                    np.r_[70.0, theta]
                    if fixed is None
                    else np.array([70.0, theta[0], fixed])
                )
                parts = [self.blocks[k](t) for k in keys]
                v, j, nuis = zip(*parts, strict=True)
                return np.concatenate(v), np.vstack(j)[:, : len(theta)], parts, t

            sols = []
            n = 2 if fixed is None else 1
            for start in ([0.30, 0.10], [0.15, 0.50], [0.5, 0.01]):
                sol = least_squares(
                    lambda t: loss(t)[0],
                    start[:n],
                    jac=lambda t: loss(t)[1],
                    bounds=[v[:n] for v in BOUNDS],
                    max_nfev=500,
                    ftol=1e-13,
                    xtol=1e-12,
                    gtol=1e-11,
                )
                if sol.success:
                    sols.append(sol)
                if n == 1:
                    break
            r, _, pieces, t = loss(min(sols, key=lambda s: s.cost).x)
            return float(r @ r), t, pieces

        return fit


GROUPS = {
    "sn": ("des",),
    "sn_step": ("des_step",),
    "clocks": ("clocks",),
    "radial": ("radial",),
    "geometry": ("geometry",),
    "clock_radial": ("clocks", "radial"),
    "clock_geometry": ("clocks", "geometry"),
    "primary": ("des", "clocks", "geometry"),
    "primary_step": ("des_step", "clocks", "geometry"),
}


def analysis(data):
    fits = {}
    output = []
    for name, keys in GROUPS.items():
        fit = data.profile(keys)
        ref = fit(0.0)
        best = fit()
        if abs(best[1][2]) < 1e-7 and ref[0] <= best[0] + 1e-8:
            best = ref
        if best[0] > ref[0] + 1e-5:
            raise ValueError("nested mismatch")
        fits[name] = best
        slope = sum(2 * res @ j[:, 1] for res, j, _ in ref[2])
        if best[1][2] == 0 and slope < -1e-5:
            raise ValueError(("wrong direction at zero", name))
        if abs((fit(1e-6)[0] - ref[0]) / 1e-6 - slope) > 0.001:
            raise ValueError(("profile slope disagreement", name))

        def edge(b, delta):
            return fit(b)[0] - best[0] - delta

        ranges = []
        b = best[1][2]
        for limit in (1, 9):
            left = 0 if edge(0, limit) <= 0 else brentq(edge, 0, b, args=(limit,))
            right = min(50.0, b + 0.1)
            while right < 50 and edge(right, limit) < 0:
                right = min(50.0, right * 2)
            if edge(right, limit) > 0:
                right = brentq(edge, b, right, args=(limit,))
            if name.startswith(("sn", "primary")):
                for x in [left, right, b, 0]:
                    cost, t, pieces = fit(x)
                    if (
                        abs(
                            data.sn[keys[0]].direct(HISTORY, t)[0]
                            - pieces[0][0] @ pieces[0][0]
                        )
                        > 1e-5
                    ):
                        raise ValueError("full likelihood check")
            ranges.extend([left, right])
        details = [""] * 4
        for k, (_, _, parameters) in zip(keys, best[2], strict=True):
            if k.startswith("des"):
                details[: len(parameters)] = parameters
            elif k == "clocks":
                details[2] = parameters[0]
            else:
                details[3] = parameters[0]
        output.append(
            [
                name,
                ref[1][1],
                ref[0],
                best[1][1],
                b,
                best[0],
                ref[0] - best[0],
                *ranges,
                *details,
                slope,
            ]
        )
        print(name, "gain", ref[0] - best[0], "b", b, "range", ranges, flush=True)
    return fits, output


def weight(z):
    x = (1 + np.asarray(z)) ** 3
    if not np.all(np.diff(x) > 0):
        raise ValueError("expected ordered redshifts")
    return (x[1] - x[0]) / (x[2] - x[0])


def curvature(z, h):
    w = weight(z)
    return 1 - (1 - w) * (h[0] / h[1]) ** 2 - w * (h[2] / h[1]) ** 2


def theory(z, t):
    a, b = t[1:]
    z = np.asarray(z)
    w = weight(z)
    g = z / (1 + z)
    f = 1 + a * ((1 + z[1]) ** 3 - 1) + b * g[1]
    k = b * (g[1] - (1 - w) * g[0] - w * g[2]) / f
    direct = curvature(z, 1 / HISTORY.evaluate(z, t)[0])
    if abs(k - direct) > 1e-10:
        raise ValueError("curvature identity failed")
    return k


def envelope(y, C, w, inverse, budget):
    # Every simultaneous confidence ellipsoid projects to Fieller intervals.
    # Relaxing the two projected ratios to a rectangle is conservative.
    bounds = []
    for i in (0, 2):
        mask = [1, i] if inverse else [i, 1]
        values = y[mask]
        cov = C[np.ix_(mask, mask)]
        if values[1] ** 2 <= budget * cov[1, 1]:
            bounds.append((0, np.inf))
        else:
            low, high = endpoints(values, cov, budget)
            bounds.append((max(low, 0.0), high))
    hi, lo = 1 - np.array([1 - w, w]) @ np.square(bounds)
    return (lo if np.isfinite(lo) else "", hi)


def radius(k):
    # A common gain cancels. Remaining independent signs are adversarial.
    return np.tanh(-np.log1p(-k) / 8)


def scan(data, fits):
    rows = []
    for name, d in (("clocks", data.cc), ("radial", data.radial)):
        inverse = name == "radial"
        critical = chi2.ppf(0.95, len(d.y))
        for ids in combinations(range(len(d.y)), 3):
            mask = list(ids)
            z, y, C = d.z[mask], d.y[mask], d.cov[np.ix_(mask, mask)]
            w = weight(z)
            k = curvature(z, 1 / y if inverse else y)
            common, step = [theory(z, fits[p][1]) for p in ("primary", "primary_step")]
            rows.append(
                [
                    name,
                    *z,
                    w,
                    k,
                    *envelope(y, C, w, inverse, 1),
                    *envelope(y, C, w, inverse, critical),
                    common,
                    step,
                    radius(step),
                ]
            )
    return rows


def forecasts(fits):
    # Geometry-only optimization on a specified grid. The amplitudes are
    # still the post-selected primary centres, with no blind interpretation.
    grid = np.arange(1, 51) / 20
    rows = []
    for name in ("primary", "primary_step"):
        t = fits[name][1]

        def value(z):
            x = z + 1
            g = z / x
            w = (x**3 - (1 + grid[0]) ** 3) / ((1 + grid[-1]) ** 3 - (1 + grid[0]) ** 3)
            y = grid / (1 + grid)
            return (
                t[2]
                * (g - (1 - w) * y[0] - w * y[-1])
                / (1 + t[1] * (x**3 - 1) + t[2] * g)
            )

        # For concave z/(1+z) as a function of x^3, the lowest chord
        # at fixed middle point uses the two outermost abscissae.
        best = grid[1:-1][np.argmax(value(grid[1:-1]))]
        for tag, z in (
            ("low", [0.1, 0.7, 1.5]),
            ("long", [0.1, 0.7, 2.3]),
            ("grid", [grid[0], best, grid[-1]]),
        ):
            k = theory(z, t)
            rows.append([name, tag, *z, weight(z), k, radius(k)])
    return rows


def penalty(rows):
    data = {r[0]: r for r in rows}
    other = data["clock_geometry"]
    for label in ("", "_step"):
        whole = data["primary" + label]
        part = data["sn" + label]
        tension = [whole[i] - part[i] - other[i] for i in (2, 5)]
        if min(tension) < -1e-6:
            raise ValueError("the unconstrained fits must be no worse")
        yield [whole[0], part[6], other[6], *tension, tension[0] - tension[1], whole[6]]


def run(study):
    out = study.args.out
    data = Data(study)
    fits, result = analysis(data)
    write(
        out / "shape_profiles.csv",
        "subset null_alpha null_chi2 alpha beta chi2 gain low1 high1 low9 high9 intercept step clock_scale ruler_scale slope_at_zero",
        result,
    )
    write(
        out / "compatibility.csv",
        "fit sn_gain clock_geometry_gain null_equality_cost extended_equality_cost equality_gain joint_gain",
        penalty(result),
    )
    write(
        out / "triples.csv",
        "sample z1 z2 z3 weight measured lo1 hi1 simultaneous_lo95 simultaneous_hi95 common_predicted step_predicted radius",
        scan(data, fits),
    )
    write(
        out / "triple_design.csv",
        "fit design z1 z2 z3 weight curvature radius",
        forecasts(fits),
    )


if __name__ == "__main__":
    run(Study(options(), write_overlap=False))
