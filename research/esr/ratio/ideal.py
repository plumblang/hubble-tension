"""Counterfactual point resolution. Give the observer extra exact information at every knot."""

from math import sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from joint import Bench, load_results
from releases import TARGET, options, write

# isort: split
from clock_review import numbers

from fluxes import CAT, ROOT, lusso, need
from lenses import ZL, ZS
from tracers import dr1_angular, tomographic, voids, wiggle


def knots(b):
    t, a = numbers()
    yield "cc15", "rate", b.study.cc.z
    yield "cc_extra", "rate", np.r_[t[:, 0], a[:, 0]]
    for name in (
        "expanded",
        "official",
        "unified",
        "narrow_split",
        "dr16_bao",
        "dr16_plus",
        *b.sf,
    ):
        yield name, "geometry", b.blocks[name].z
    yield "carbon", "geometry", np.array([1.47, 1.92])
    yield "dr14", "geometry", np.r_[0.72, tomographic(b.args).z]
    yield "wiggle", "geometry", wiggle(b.args).z
    yield "voids", "geometry", voids(b.args)[0]
    yield "angular", "distance", next(dr1_angular(b.args))[1].z
    for key in ("des", "pp", "union15", "union17", "union18"):
        yield key, "distance", b.sn[key].z
    yield "lenses", "distance", np.r_[ZL, ZS]
    hi = np.loadtxt(need(b.args, ROOT, "dat/indat/Union2020v16.dat", CAT)).T
    yield (
        "hii",
        "geometry",
        hi[3, (hi[7] > 0) & (hi[1] - hi[4] <= 1.83) & (hi[3] <= 2.5)],
    )
    z = lusso(b.args)[3]
    yield "qso", "distance", z[z <= 2.5]
    z = np.loadtxt(
        b.args.out / "gamma_overlap.csv", skiprows=1, delimiter=",", usecols=[2]
    )
    yield "amati", "distance", z[z <= 2.5]


def audit(b):
    log = []
    groups = {}
    for label, kind, z in knots(b):
        z = np.unique(np.round(z, 13))
        for t in TARGET:
            l = z[z < t]
            u = z[z > t]
            log.append(
                [
                    label,
                    kind,
                    t,
                    len(z),
                    max(l) if l.size else "",
                    sum(z == t),
                    min(u) if u.size else "",
                ]
            )
        inside = abs(z - 1.5) < 0.0002
        if np.any(inside & ((z != 1.5) | (kind != "distance"))):
            raise ValueError(("pulse intersects observation", label, z[inside]))
        groups[label] = z
    write(b.args.out / "neighbours.csv", "data kind target knots left at right", log)
    return groups


def span(x, y, a, b):
    root = (sqrt(a) - sqrt(b)) ** 2
    return (y - x) * b + x * root, (y - x) * a - y * root


def attainable(t, knots, omega):
    x0, m, x1 = 1 + max(knots[knots < t]), 1 + t, 1 + min(knots[knots > t])

    def f(x):
        return (1 - omega + omega * x**3) ** (-0.5)

    a, b = f(x0), f(x1)
    u0, u1 = max(b, a * (x0 / m) ** 2), min(a, b * (x1 / m) ** 2)
    pieces = np.array([quad(f, x0, m)[0], quad(f, m, x1)[0]])

    def scenario(u):
        return np.array([span(x0, m, a, u), span(m, x1, u, b)])

    def limits(u):
        v = scenario(u)
        if t in knots:
            return (v[:, 1] - pieces).min(), (v[:, 0] - pieces).max()
        return v.sum(axis=0)[::-1] - pieces.sum()

    # Both area extrema increase with the intermediate inverse rate.
    lower = (
        u0
        if limits(u0)[0] >= 0
        else brentq(lambda u: limits(u)[0], u0, f(m), xtol=1e-15)
    )
    upper = (
        u1
        if limits(u1)[1] <= 0
        else brentq(lambda u: limits(u)[1], f(m), u1, xtol=1e-15)
    )

    def weights(u):
        v = scenario(u)
        if t not in knots:
            v = np.repeat(v.sum(axis=0)[None, :], 2, axis=0)
            areas = np.repeat(pieces.sum(), 2)
        else:
            areas = pieces
        weight = (areas - v[:, 0]) / (v[:, 1] - v[:, 0])
        weight = np.clip(weight, 0.0, 1.0)
        if np.max(abs(v[:, 0] + weight * (v[:, 1] - v[:, 0]) - areas)) > 1e-13:
            raise ValueError(("unattainable integral", x0, m, x1, weight))
        return weight

    return (
        lower,
        upper,
        [
            x0 - 1,
            x1 - 1,
            int(t in knots),
            a,
            f(m),
            b,
            *pieces,
            lower,
            upper,
            *weights(lower),
            *weights(upper),
        ],
    )


def run(b):
    groups = audit(b)
    ref = load_results(
        b.args.out, "des_step", "expanded", b.panel("des_step", "expanded")
    )["lcdm"]
    results = []
    pat = []
    for label, names in [
        ("official", ["official"]),
        ("expanded", ["expanded", "cc15"]),
        ("main", ["expanded", "cc15", "des"]),
        ("all", list(groups)),
    ]:
        z = np.unique(np.concatenate([groups[k] for k in names]))
        widths = []
        for t in TARGET:
            l, h, row = attainable(t, z, ref.theta[1])
            widths.append((l, h))
            pat.append([label, t, *row])
        a, big = widths
        results.append([label, len(z), big[0] / a[1], big[1] / a[0]])
    write(b.args.out / "ideal.csv", "knots n R_min R_max", results)
    write(
        b.args.out / "ideal_witnesses.csv",
        "knots t left right centre_distance l centre r area1 area2 low high low_mix1 low_mix2 high_mix1 high_mix2",
        pat,
    )
    for row in results:
        print(*row)


if __name__ == "__main__":
    run(Bench(options()))
