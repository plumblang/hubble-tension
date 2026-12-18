"""Within-release low-z shape tests with no absolute SN magnitude."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.spatial.distance import cdist

from cluster_fit import table
from joint import MAIN
from local_offsets import curve
from local_refit import BENT
from local_sample import cmb, column, load, sky
from menu_summary import snapshot
from releases import MODELS, options, write

# isort: split
from observations import SOURCES, C, load_cov

M = 5 / np.log(10)
ZTF = (
    "baseline",
    "bulk",
    "correlated",
    "v150",
    "v350",
    "after023",
    "middle",
    "spectra",
    "season",
    "local",
    "drift",
    "colour",
    "stretch",
    "scatter",
    "redshift_floor",
    "before_oct",
    "after_nov",
    "early",
    "revised",
    "revised_bulk",
    "revised_correlated",
    "before_oct_revised",
    "bulk_drift",
)
PP = ("near", "wide", "after023", "ladder", "common")
NAMES = (
    "lcdm",
    "exponential",
    "indexpower",
    "cpl",
    "fluid",
    "b4_05_12345",
    BENT,
    "b5_10_123456789a",
)


def restricted(out):
    for r in table(out / "local_refit.csv"):
        if r["result"] != "open":
            t = np.array(
                [float(r[k]) for k in ["h", *[f"p{j}" for j in range(1, 13)]] if r[k]]
            )
            yield r["law"], r["sample"], r["model"], t, float(r["amplitude"])


def subjects(a):
    for case, s, k, t, A in snapshot(a):
        if case == "continued" or k in ("exponential", "indexpower"):
            yield case, s, k, t, A
    yield from restricted(a.out)


def indicator(a):
    return {str(k): (a == k).astype(float) for k in np.unique(a)[1:]}


@dataclass
class Diagram:
    kind: str
    z: np.ndarray
    y: np.ndarray
    design: dict
    cov: np.ndarray
    vectors: np.ndarray

    def projection(self):
        n = len(self.y)
        W = solve_triangular(cholesky(self.cov, lower=True), np.eye(n), lower=True)
        X = np.column_stack(list(self.design.values()))
        WX = W @ X
        if np.linalg.matrix_rank(WX) != len(self.design):
            raise ValueError((self.kind, "rank"))
        Q, R = np.linalg.qr(WX)
        B = solve_triangular(R, Q.T @ W)
        P = W - Q @ (Q.T @ W)
        if np.max(abs(P @ X)) > 1e-9 or np.max(abs(B @ X - np.eye(len(R)))) > 1e-9:
            raise ValueError("residual maker")
        return P, B

    def subset(self, keep):
        return Diagram(
            self.kind,
            self.z[keep],
            self.y[keep],
            {k: v[keep] for k, v in self.design.items() if np.any(v[keep])},
            self.cov[np.ix_(keep, keep)],
            self.vectors[keep],
        )


def ztf(data, choice):
    if choice not in ZTF:
        raise ValueError(choice)
    low, high = {"after023": (0.023, 0.06), "middle": (0.015, 0.05)}.get(
        choice, (0.01, 0.06)
    )
    keep = data.cut(low, high, choice == "spectra")

    if choice in ("before_oct", "before_oct_revised"):
        keep &= column(data.ztf, "t0") < 58757
    if choice == "after_nov":
        keep &= column(data.ztf, "t0") >= 58788

    def x(k, t=float):
        return column(data.ztf, k, t)[keep]

    n = sum(keep)
    hel = x("redshift")
    vectors = sky(x("ra"), x("dec"))
    z = cmb(hel, vectors)
    vals = -2.5 * np.log10(x("x0")) - 5 * np.log10(z * (1 + hel))
    if choice == "early" or "revised" in choice:
        vals += np.interp(hel, *curve("early" if choice == "early" else "revised"))
    mass = column(data.global_host, "mass")[keep]
    design = {
        "intercept": np.ones(n),
        "stretch": x("x1"),
        "colour": x("c"),
        "mass": mass > 10,
        "missing": ~np.isfinite(mass),
    }
    if choice == "spectra":
        design.update(indicator(x("source", str)))
    if choice == "season":
        design.update(indicator(np.floor((x("t0") - 58119) / 365.25)))
    if choice == "local":
        g = column(data.local, "restframe_gz")[keep]
        design.update(red=g > 1, unknown=~np.isfinite(g))
    if "drift" in choice:
        design["mag_per_z"] = z - 0.035
    if choice == "colour":
        design.update(colour_squared=x("c") ** 2, colour_z=x("c") * (z - 0.035))
    if choice == "stretch":
        design["break"] = np.maximum(0, x("x1") + 0.5)
    h = (1 + z) / z * M / C
    if "bulk" in choice:
        for i, k in enumerate("XYZ"):
            design["velocity_" + k] = h * vectors[:, i]
    design = {k: v.astype(float) for k, v in design.items() if np.any(v)}
    jac = [-0.5 * M / x("x0"), 0.14, -3.1]
    variance = sum(
        (j * x(k + "_err")) ** 2 for k, j in zip(("x0", "x1", "c"), jac, strict=True)
    )
    for i, j, k in [(0, 1, "x0_x1"), (0, 2, "x0_c"), (1, 2, "x1_c")]:
        variance += 2 * jac[i] * jac[j] * x("cov_" + k)
    if not np.isfinite(variance).all() or np.min(variance) <= 0 or min(z) <= 0:
        raise ValueError("photometry")
    noise = {
        "v150": 150,
        "v350": 350,
        "correlated": 150,
        "revised_correlated": 150,
    }.get(choice, 250)
    scatter = 0.18 if choice == "scatter" else 0.12
    sz = x("redshift_err")
    if choice == "redshift_floor":
        sz = np.maximum(sz, 0.00015)
    cov = np.diag(
        variance
        + scatter**2
        + (noise * h) ** 2
        + (M * sz * (1 + z) / (1 + hel) / z) ** 2
    )
    if "correlated" in choice:
        pos = z[:, None] * vectors
        dipole = (200 * h)[:, None] * vectors
        cov += (dipole @ dipole.T) * np.exp(
            -0.5 * cdist(pos, pos, "sqeuclidean") / 0.01**2
        )
    return Diagram(choice, z, vals, design, cov, vectors)


def pantheon(data, cov, choice):
    if choice not in PP:
        raise ValueError(choice)
    mask = data.kept(
        0.023 if choice == "after023" else 0.01,
        0.06 if choice == "near" else 0.15,
        choice == "ladder",
    )

    def x(k):
        return column(data.pp, k)[mask]

    z = x("zHD")
    y = x("m_b_corr") - 5 * np.log10(z * (1 + x("zHEL")))
    design = {"intercept": np.ones(len(z))}
    if choice != "common":
        design.update(indicator(x("IDSURVEY").astype(int)))
    return Diagram(
        choice, z, y, design, cov[np.ix_(mask, mask)], sky(x("RA"), x("DEC"))
    )


def predictions(items):
    @lru_cache(maxsize=5)
    def compute(key):
        z = np.frombuffer(key)
        return np.column_stack(
            [M * np.log(MODELS[k].evaluate(z, t)[1] / z) for _, _, k, t, _ in items]
        )

    return compute


def score(d, values, refs):
    P, B = d.projection()
    resid = d.y[:, None] - values
    e = P @ resid
    coef = B @ resid
    null = e[:, refs]
    delta = null - e
    chi = np.sum(e**2, axis=0)
    norm = np.linalg.norm(delta, axis=0)
    gain = np.sum(delta * null, axis=0)
    nonzero = norm > 1e-7
    z0 = np.divide(gain, norm, where=nonzero, out=np.zeros_like(gain))
    if np.max(abs(chi - chi[refs] - (norm**2 - 2 * gain))) > 1e-8:
        raise ValueError("inconsistent projection")
    return chi, norm, z0, z0 - norm, coef


def run(args):
    data = load(args)
    cov, _ = load_cov(args.cache / SOURCES[1][1])
    items = list(subjects(args))
    index = {
        s: next(i for i, (_, l, k, _, _) in enumerate(items) if l == s and k == "lcdm")
        for s in MAIN
    }
    refs = np.array([index[s] for _, s, *_ in items])
    predict = predictions(items)
    rows, detail, regions = [], [], []
    for name, cases in (("ztf", ZTF), ("pp", PP)):
        for tag in cases:
            d = ztf(data, tag) if name == "ztf" else pantheon(data, cov, tag)
            y = predict(d.z.tobytes())
            chi, norm, z0, za, cs = score(d, y, refs)
            for i, (law, s, k, t, _) in enumerate(items):
                ok = norm[i] > 1e-7
                rows.append(
                    [
                        name,
                        tag,
                        law,
                        s,
                        k,
                        len(y),
                        len(d.design),
                        chi[i],
                        chi[i] - chi[refs[i]],
                        norm[i],
                        z0[i] / norm[i] if ok else "",
                        1 / norm[i] if ok else "",
                        z0[i] if ok else "",
                        za[i] if ok else "",
                        ("flagged" if abs(za[i]) > 3 else "inside") if ok else "same",
                    ]
                )
                if k in NAMES:
                    detail.extend(
                        [name, tag, law, s, k, key, cs[j, i]]
                        for j, key in enumerate(d.design)
                    )
            if (name, tag) == ("ztf", "baseline"):
                sector = (d.vectors > 0) @ np.array([1, 2, 4])
                for j in range(8):
                    keep = sector != j
                    q, u, r, v, _ = score(d.subset(keep), y[keep], refs)
                    for i, (law, s, k, _, _) in enumerate(items):
                        if k in NAMES and k != "lcdm":
                            regions.append(
                                [
                                    j,
                                    sum(~keep),
                                    law,
                                    s,
                                    k,
                                    q[i] - q[refs[i]],
                                    u[i],
                                    r[i],
                                    v[i],
                                ]
                            )
    write(
        args.out / "local_light.csv",
        "catalogue variant law sample model n parameters chi delta_chi separation fraction uncertainty reference_pull point_pull diagnostic",
        rows,
    )
    write(
        args.out / "local_nuisance.csv",
        "catalogue variant law sample model term coefficient",
        detail,
    )
    write(
        args.out / "local_sky.csv",
        "octant omitted law sample model delta_chi separation reference_pull point_pull",
        regions,
    )


if __name__ == "__main__":
    run(options())
