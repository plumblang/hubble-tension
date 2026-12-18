"""Reconstruct the actual DESI D4000n hinge operator from Loubser Fig. 5."""

import numpy as np
import pymupdf

from archive import runs
from external import LOUBSER, CORR
from observations import options, K, write, fetch
from search import Study
from stacks import prediction
from validation import PROBES

DOI = "https://arxiv.org/pdf/"
PDF = "2511.02730v1"
PIN = "3ac2b5c5a5b2051108e0a925a45e99bcd5dbe8f0259ac80e2aadd7252de61a60"


def read_figure(args):
    path = args.cache / PDF
    if args.offline and not path.exists():
        raise FileNotFoundError(path)
    fetch(args.cache, DOI, PDF, PIN)
    with pymupdf.open(stream=path.read_bytes(), filetype="pdf") as pdf:
        paths = pdf[5].get_drawings()
    # Outer spine coordinates in PDF points, y increases down the page.
    rect = [
        p["rect"]
        for p in paths
        if p["type"] == "s"
        and p["rect"].y0 < 100
        and p["rect"].height > 180
        and p["rect"].width < 0.01
    ]
    left = min(b.x0 for b in rect)
    right = max(b.x0 for b in rect)
    top = min(b.y0 for b in rect)
    bottom = max(b.y1 for b in rect)
    if not np.allclose(
        [left, right, top, bottom], [91.083, 522.356, 59.747, 255.261], atol=0.001
    ):
        raise ValueError("Fig. 5 frame changed")
    rows = []
    for used, color in enumerate([(1, 0, 1), (0, 1, 1)]):
        for d in paths:
            if d["type"] != "s" or d["color"] != color or len(d["items"]) != 1:
                continue
            x, lo, xx, hi = d["rect"]
            if lo < 130:
                continue  # legend
            raw = 0.2 + 0.9 * (x - left) / (right - left)
            z = round(raw, 3)
            if not 0.3 < z < 1:
                continue
            if abs(raw - z) > 1e-5 or abs(x - xx) > 0.001:
                raise ValueError("error bar")
            val = 2.6 - 1.3 * ((lo + hi) / 2 - top) / (bottom - top)
            sigma = (hi - lo) * 0.65 / (bottom - top)
            rows.append([z, val, sigma, used, x, lo, hi])
    keep = np.array(sorted([r for r in rows if r[3]]))
    allrows = np.array(sorted([r for r in rows if not r[3]]))
    if (
        len(keep) != 53
        or len(allrows) != 70
        or not np.allclose(
            keep[:, :3], allrows[np.isin(allrows[:, 0], keep[:, 0]), :3], atol=1e-6
        )
    ):
        raise ValueError((len(keep), len(allrows)))
    allrows[:, 3] = np.isin(allrows[:, 0], keep[:, 0])
    write(args.out / "figure5.csv", "z Dn se used x_pt top_pt bottom_pt", allrows)
    return keep[:, :3].T, allrows[:, :3].T


def operator(z, err, weighted):
    X = np.column_stack(
        [np.ones_like(z), z, np.maximum(z - 0.55, 0), np.maximum(z - 0.78, 0)]
    )
    w = 1 / err if weighted else np.ones_like(z)
    L = np.linalg.pinv(w[:, None] * X) * w
    J = np.cumsum(L[1:], axis=0)
    return J, X @ L


def calculate(a):
    data = read_figure(a)
    _, _, z_eff, pub, stat, syst = LOUBSER.T
    E = np.hypot(stat, syst)
    W = np.linalg.inv(np.linalg.cholesky(CORR * E[:, None] * E))
    study = Study(a)
    checks = []
    projections = []
    points = [
        p
        for p in runs(study)
        if p.tag == "restricted"
        or (p.group in ("des", "des_step", "pp") and p.result.model.label in PROBES)
    ]
    for label, (z, t, se) in zip(["clipped", "all"], data, strict=True):
        for weighted in [False, True]:
            J, S = operator(z, se, weighted)
            slope = J @ t
            calibration = 0.061
            predicted = -K * calibration / (slope * (1 + z_eff))
            dispersion = np.linalg.norm(J * se, axis=1)
            red = np.linalg.norm((t - S @ t) / se) ** 2 / (len(z) - 4)
            checks.append(
                [label, int(weighted), len(z), red, *slope, *predicted, *dispersion]
            )
            if label == "clipped" and not weighted:
                if (
                    abs(red - 1.85) > 0.005
                    or max(abs(slope + np.array([0.462, 0.299, 0.301]))) > 0.00051
                ):
                    raise ValueError("reported hinge fit")
                write(
                    a.out / "hinge.csv", "z low middle high", np.column_stack([z, J.T])
                )
            for p in points:
                age = prediction(p.result, z)
                dt = J @ age
                est = -K / ((1 + z_eff) * dt)
                residual = W @ (est - pub)
                central = label == "clipped" and not weighted
                # The same offsets are allowed for all backgrounds. Alternate
                # weights and unclipped data have no released slope covariance.
                X = np.column_stack([np.ones(len(z)), age]) / se[:, None]
                target = t / se
                beta = np.linalg.lstsq(X, target, rcond=None)[0]
                Y = target - X[:, 1] * calibration
                fixed = Y - X[:, 0] * (X[:, 0] @ Y) / (X[:, 0] @ X[:, 0])
                panels = X @ beta - target
                projections.append(
                    [
                        label,
                        int(weighted),
                        p.tag,
                        *est,
                        residual @ residual if central else "",
                        fixed @ fixed,
                        beta[1],
                        panels @ panels,
                    ]
                )
    write(
        a.out / "slopes.csv",
        "sample weighted n reduced_chi2 slope1 slope2 slope3 H1 H2 H3 propagated_se1 propagated_se2 propagated_se3",
        checks,
    )
    write(
        a.out / "bin_response.csv",
        "sample weighted tag H1 H2 H3 published_chi2 fixed_A_index_chi2 fitted_A profiled_index_chi2",
        projections,
    )


if __name__ == "__main__":
    calculate(options())
