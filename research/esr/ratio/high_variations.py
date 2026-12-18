"""Sensitivity of the high-bin challenge to data reduction and conditioning."""

import numpy as np

from cluster_fit import table
from cross_survey import WHOLE, intersect
from high_forest import Distances, Z, variants
from high_pairs import bands
from joint import Bench
from predictions import FOREST_CUT
from published_shapes import Allowed, aspect, logF
from releases import MODELS, options, write


def alternatives(args):
    yield from variants(args)
    for row in table(args.out / "high_shifts.csv"):
        if row["z"] != str(Z) or row["model"] != "lcdm":
            continue
        label = "variation_" + row["variation"]
        rho = float(row["assumed_rho"])
        sd = np.array([float(row[k]) for k in ["sU", "sV"]])
        y = np.array([float(row[k]) for k in ["U", "V"]])
        yield Distances(label, y, np.outer(sd, sd) * np.array([[1.0, rho], [rho, 1.0]]))


def best(d, g, a, b):
    # At a trial shape the four normalised losses are three convex
    # quadratics in A and one constant. A minimizer of their maximum
    # is at an endpoint, stationary point or pairwise intersection.
    term = np.column_stack([g, -d.y])
    C = term.T @ np.linalg.solve(d.c, term) / FOREST_CUT
    coeff = [(C[0, 0], 2 * C[0, 1], C[1, 1])]
    coeff.extend(
        (v * v / s, -2 * v * y / s, y * y / s)
        for v, y, s in zip(g, d.y, 9 * np.diag(d.c), strict=True)
    )
    q = np.array(coeff)
    test = [a, b, *(-q[:, 1] / (2 * q[:, 0]))]
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        for r in np.roots(q[i] - q[j]):
            if r.imag == 0:
                test.append(r.real)
    x = np.clip(test, a, b)
    v = q @ np.array([x * x, x, np.ones_like(x)])
    A = x[np.argmin(v.max(axis=0))]
    e = A * g - d.y
    z = e / np.sqrt(np.diag(d.c))
    ang = d.pull(g[1] / g[0])
    chi = e @ np.linalg.solve(d.c, e)
    parts = np.abs([*z, ang, 3 * np.sqrt(chi / FOREST_CUT)])
    return [
        max(parts) / 3,
        A,
        *z,
        ang,
        chi,
        ("radial", "transverse", "AP", "joint")[np.argmax(parts)],
    ]


def run(b):
    args = b.args
    screen = Allowed(b)
    data = list(alternatives(args))
    ranges = bands(args.out)
    points = table(args.out / "published_regions.csv")
    heads = ("all", "without_older_forest", "without_unified")
    results = []
    for k, (lo, hi) in ranges.items():
        for panel in heads:
            (row,) = [r for r in points if r["model"] == k and r["panel"] == panel]
            left, right = float(row["lower"]), float(row["upper"])
            if panel == "all" and not lo < left < right < hi:
                raise ValueError("wrong bounds")
            active = screen.panels[panel]
            opts = data if panel == "all" else data[:1]
            tested = {d.label: [] for d in opts}
            for p in np.linspace(left + 1.0e-7, right - 1.0e-7, 121):
                detail = screen.intervals(MODELS[k], p)
                spans = WHOLE
                for name in active:
                    spans = intersect(spans, detail[name])
                if not spans:
                    continue
                F = aspect(k, p, Z)
                g = np.exp(-0.5 * logF(k, Z, p)) * np.array([1.0, F])
                for d in opts:
                    for a, c in spans:
                        tested[d.label].append([*best(d, g, a, c), p, F, a, c])
            for d in opts:
                vals = tested[d.label]
                if not vals:
                    raise ValueError("no admissible points")
                x = min(vals)
                anchor = np.clip(d.F, aspect(k, lo, Z), aspect(k, hi, Z))
                ap_min = d.pull(anchor)
                status = (
                    "witness"
                    if x[0] <= 1
                    else "outside_AP"
                    if panel == "all" and abs(ap_min) > 3
                    else "no_sample"
                )
                results.append(
                    [
                        k,
                        panel,
                        d.label,
                        status,
                        len(vals),
                        *x,
                        ap_min if panel == "all" else "",
                        *d.limits,
                    ]
                )
    write(
        args.out / "high_variations.csv",
        "model panel extraction status count scale_factor A radial transverse AP joint active shape F A_lo A_hi nearest_AP BAO_low BAO_high",
        results,
    )


if __name__ == "__main__":
    run(Bench(options()))
