"""A common early-bend contrast in the two local Hubble diagrams."""

import numpy as np

from cluster_proof import functions, literal
from local_light import pantheon, predictions, subjects, ztf
from local_refit import BENT
from local_sample import load
from menu_verify import render
from ratio_proof import claim
from releases import MODELS, options, write
from transition_proof import tree

# isort: split
from observations import SOURCES, load_cov
from resolution import extra, proof

MEASURES = (
    "baseline",
    "bulk",
    "correlated",
    "revised_correlated",
    "before_oct",
    "after023",
    "bulk_drift",
    "near",
)
HEADER = """-- Retrospective within-sample prediction along the difference
-- between two *fixed* curves. Assume flat FLRW and transparent propagation,
-- the release redshifts, selection, projected nuisance columns, weights,
-- covariance, distance quadrature and Chebyshev compression. For each curve
-- require agreement with its direct projection and check which side of the
-- declared diagnostic it occupies. These residuals are not a discovery test.
import std.cosmology.flrw (E_flat)
import std.math.quadrature (gauss_legendre_8)
"""


def stencil(z, n=18):
    if min(z) <= 0 or max(z) > 0.07:
        raise ValueError("outside projection")
    angle = (np.arange(n) + 0.5) * np.pi / n
    x = np.cos(angle)
    nodes = 0.035 * (1 + x)
    delta = (z / 0.035 - 1)[:, None] - x
    if np.min(abs(delta)) < 1e-10:
        raise ValueError("node too close")
    w = (-1.0) ** np.arange(n) * np.sin(angle) / delta
    return nodes, w / w.sum(1, keepdims=True)


def compress(d, ref, bend):
    P, _ = d.projection()
    t = P @ (bend - ref)
    w = t @ P / (t @ t)
    if (
        abs(w @ (bend - ref) - 1) > 1.0e-9
        or max(abs(w @ v) for v in d.design.values()) > 1.0e-8
    ):
        raise ValueError("nuisance survived")
    value = w @ (d.y - ref)
    error = np.sqrt(w @ d.cov @ w)
    if abs(error * np.linalg.norm(t) - 1) > 1.0e-9:
        raise ValueError("uncertainty")
    return w, value, error


def study(a):
    results, weights, summary = [], [], []
    data = load(a)
    cov, _ = load_cov(a.cache / SOURCES[1][1])
    models = list(subjects(a))

    def index(k):
        return next(
            i
            for i, item in enumerate(models)
            if item[:3] == ("continued", "des_step", k)
        )

    base, sharp = map(index, ["lcdm", BENT])
    f = predictions(models)
    text = HEADER
    curves = {}
    for i, (law, s, k, t, A) in enumerate(models):
        if s == "des_step" and (
            k == BENT or k in ("lcdm", "b4_05_12345") and law == "continued"
        ):
            tag = f"local_{law}_{k}"
            curves[i] = tag
            text += functions(tag, MODELS[k], t, render)
    for name in MEASURES:
        if name == "near":
            d = pantheon(data, cov, name)
            ids = np.flatnonzero(data.kept())
        else:
            d = ztf(data, name)
            ids = np.flatnonzero(data.cut(low=0.023 if name == "after023" else 0.01))
            if name == "before_oct":
                ids = np.array([j for j in ids if float(data.ztf[j]["t0"]) < 58757])
        y = f(d.z.tobytes())
        w, obs, sd = compress(d, y[:, base], y[:, sharp])
        prediction = w @ (y - y[:, [base]])
        weights.extend([name, j, z, r] for j, z, r in zip(ids, d.z, w, strict=True))
        nodes, V = stencil(d.z)
        W = w @ V
        ref = w @ y[:, base]
        approx = W @ f(nodes.tobytes()) - ref
        gap = max(abs(prediction - approx))
        if gap > 2.0e-8:
            raise ValueError(("compression", name, gap))
        summary.append(
            [
                name,
                len(w),
                obs,
                sd,
                obs / sd,
                (obs - 1) / sd,
                ref,
                gap,
                w.sum(),
                w @ d.z,
            ]
        )
        for i, (law, s, k, *_) in enumerate(models):
            r = (obs - prediction[i]) / sd
            results.append(
                [
                    name,
                    law,
                    s,
                    k,
                    prediction[i],
                    r,
                    "flagged" if abs(r) > 3 else "inside",
                ]
            )
            if i not in curves:
                continue
            tag = curves[i]
            label = tag + "_" + name
            pred = tree(
                f"({literal(v)})*ln({tag}_radial({literal(z)})/{literal(z)})"
                for v, z in zip(W, nodes, strict=True)
            )
            text += f"def {label} = (5/ln(10))*{pred}-({literal(ref)})\n"
            side = ">" if abs(r) > 3 else "<"
            text += claim(
                label + "_projection",
                f"""({label}-({literal(prediction[i])}))^2 < 1/100000000000000
    and ({label}-({literal(obs)}))^2 {side} (3*{literal(sd)})^2""",
            )
    return text, summary, weights, results


def run(a):
    text, s, w, r = study(a)
    if not a.replay:
        write(
            a.out / "local_direction.csv",
            "variant n measured sigma null_pull raw_pull reference interpolation_gap constant linear",
            s,
        )
        write(a.out / "local_weights.csv", "variant row z weight", w)
        write(
            a.out / "local_projection.csv",
            "variant law sample model fraction residual diagnostic",
            r,
        )
    proof(a, "local.plumb", text, "local_native.csv")


if __name__ == "__main__":
    run(options(extra))
