"""Alternative survey reductions. Template and tracer transfer remain conditional."""

import re

import numpy as np

from geometry import score
from releases import (
    AP,
    DM,
    DV,
    FOCUS,
    MODELS,
    Block,
    options,
    paper,
    prior,
    require,
    write,
)


def dr14(args):
    require(
        paper(args, "1909.07742v3", [1, 8]),
        ["105.8", "15.7", "0.72", "0.676", "0.022", "0.00064"],
    )
    require(paper(args, "1801.03043v3", [3]), ["0.1190", "0.022", "147.78"])
    s = paper(args, "1801.03043v3", [13])
    require(s, ["148.11", "12.75", "150.32", "10.50", "1774.59", "94.83", "1.526"])
    # In both analyses H is reported multiplied by r_d / r_d^fid. Use matching
    # fiducial rulers, up to realization and numerical implementation caveats.
    for tag, v, width in (
        ("dr14_tomographic", 148.11, 12.75),
        ("dr14_single", 150.32, 10.50),
    ):
        yield (
            tag,
            (0.72, 1.526),
            np.array([105.8, v]),
            np.diag(np.square([15.7, width])),
            "common_fiducial_zero",
        )


def tomographic(args):
    text = paper(args, "1801.03043v3", [13])
    s = text.split("Table 3. The upper")[0]
    z = np.array([0.978, 1.230, 1.526, 1.944])
    pairs = np.array(re.findall(r"(\d+\.\d+) ± (\d+\.\d+)", s), float).reshape(-1, 4, 2)
    a, h = pairs[4:6]
    if a[0, 0] != 1586.18 or h[2, 0] != 148.11:
        raise ValueError("Table 2")
    # Table 3 lower triangle is *normalized precision*, not a second estimate of correlation.
    section = text.split("Table 3. The upper")[1].split("Table 4. The")[0]
    lines = section.split("1/si\n")[-1]
    tokens = re.findall(r"\)\n((?:-?\d+\n){12})([0-9.]+)", lines)
    if len(tokens) != 12:
        raise ValueError("tomographic covariance")
    matrix = np.array([values.split() for values, _ in tokens], float) / 1e4
    corr = np.triu(matrix) + np.triu(matrix, 1).T
    if not np.all(np.diag(corr) == 1):
        raise ValueError("correlation order")
    prec = np.linalg.inv(corr)
    diag = np.sqrt(np.diag(prec))
    if np.max(abs(np.tril(prec / np.outer(diag, diag) - matrix, -1))) > 0.005:
        raise ValueError("Table 3 check on precision")
    means, width = np.stack([a, h], axis=1).reshape(8, 2).T
    indices = np.flatnonzero(np.arange(12) % 3 != 2)
    cov = corr[np.ix_(indices, indices)] * np.outer(width, width)
    return Block(np.repeat(z, 2), means, cov, np.tile(["DA_scaled", "H_scaled"], 4))


def tomography_cost(b, r, I):
    # a = (c/H0)*r_d^fid/r_d > 0 in Mpc. Direction-dependent inverse scale.
    da = b.role == "DA_scaled"
    p = b.W @ (da * I / (1 + b.z))
    q = b.W @ ((~da) * 299792.458 / r)
    y = b.W @ b.y
    vals = []
    for a in np.roots([p @ p, -p @ y, 0, q @ y, -q @ q]):
        if a.real > 0 and abs(a.imag) < 1e-6:
            res = a.real * p + q / a.real - y
            vals.append((res @ res, a.real))
    return min(vals)


def wiggle_cov(args):
    text = paper(args, "1204.3674v2", [5])
    v = np.array(re.findall(r"\d+\.\d{3}", text[text.index("1.156") :]), float)
    if len(v) != 45:
        raise ValueError("Table 2 covariance")
    cov = np.zeros((9, 9))
    cov[np.triu_indices(9)] = v / 1000
    cov += np.triu(cov, 1).T
    np.linalg.cholesky(cov)
    z = np.array([0.44, 0.6, 0.73])
    y = np.array([0.474, 0.442, 0.424, 0.482, 0.650, 0.865, 0.413, 0.390, 0.437])
    require(text, [f"{x:.3f}" for x in y])
    return z, y, cov


def wiggle(args):
    z, y, cov = wiggle_cov(args)
    z = np.tile(z, 2)
    # z A(z) is proportional to DV. Treat its proportionality as a free scale,
    # unrelated to the BAO fits. Marginalize f*sigma8.
    scale = np.r_[z[:3], np.ones(3)]
    return Block(
        z, scale * y[:6], np.outer(scale, scale) * cov[:6, :6], np.repeat([DV, AP], 3)
    )


def voids(args):
    text = paper(args, "2205.06258v2", [14])
    z = np.array([0.15, 0.26, 0.35, 0.47, 0.54, 0.69])
    y = np.array([0.156, 0.273, 0.397, 0.556, 0.642, 0.868])
    require(text, [f"{x:.3f}" for x in y])
    # Use the upper/lower reported error on the side of the prediction.
    return (
        z,
        y,
        np.array([0.008, 0.008, 0.009, 0.011, 0.012, 0.017]),
        np.array([0.007, 0.008, 0.009, 0.011, 0.012, 0.017]),
    )


def dr1_angular(args, omega=0.315):
    txt = paper(args, "2610.10215v1", [18])
    z = np.array([0.51, 0.71, 0.93, 1.32, 1.49])
    # Eq. 6.1 with a *shape* approximation to the Planck fiducial at low z.
    # Its normalization is arbitrary. LRG3 is replaced by LRG3+ELG1.
    ref = MODELS["lcdm"].evaluate(z, np.array([70.0, omega]))[1]
    for label, y, s in [
        (
            "pre",
            [0.9703, 0.9540, 0.9321, 0.9943, 1.0540],
            [0.0259, 0.0290, 0.0259, 0.0338, 0.0376],
        ),
        (
            "post",
            [0.9761, 0.9822, 0.9866, 0.9808, 1.0580],
            [0.0276, 0.0257, 0.0249, 0.0407, 0.0282],
        ),
    ]:
        require(txt, [f"{v:.4f}" for v in [*y, *s]])
        yield label, Block(z, y * ref, np.diag((s * ref) ** 2), np.repeat(DM, 5))


def run(args):
    b = tomographic(args)
    w = wiggle(args)
    z, V, l, u = voids(args)
    j = w.subset(w.role == AP)
    cases = {"wiggle_af": w, "wiggle_f": j}
    for om in (0.315, 0.307, 0.323):
        for name, t in dr1_angular(args, om):
            cases[f"dr1_{name}_{int(om * 1000)}"] = t
            if om == 0.315:
                cases[f"dr1_{name}_noqso"] = t.subset(t.z < 1.49)
    rows = []
    for fit in ("des_late", "des_late_step", "des", "des_step"):
        for k, p in prior(fit).items():
            chi, a = tomography_cost(b, *p.values(b.z))
            raw = p.values(z)
            d = raw[1] / raw[0] - V
            vals = [score(x, *p.values(x.z))[1] for x in cases.values()]
            rows.append([fit, k, a, chi, *vals, *(d / np.where(d > 0, u, l))])
    columns = (
        "training model dr14_amplitude dr14_chi2 "
        + " ".join(cases)
        + " "
        + " ".join(f"void_{i}_pull" for i in range(6))
    )
    write(args.out / "tracers.csv", columns, rows)
    write(args.out / "tracer_focus.csv", columns, (r for r in rows if r[1] in FOCUS))


if __name__ == "__main__":
    run(options())
