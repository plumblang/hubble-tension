"""Strong-lens distance likelihoods conditional on the H0LiCOW lens models."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial.distance import cdist
from scipy.stats import gaussian_kde, norm, qmc

from joint import MAIN, Bench, load_results, ratio
from releases import FOCUS, MODELS, need, options, paper, require, write

C = 299792.458
BASE = "https://raw.githubusercontent.com/shsuyu/H0LiCOW-public/57cf97357e16a94ba0065472bd4185cfbc604aa3/"
FILES = {
    "H0_inference.ipynb": "57edb89ca8c134f3709465b776045409c8a92c20116e9fa0548417078f27eeeb",
    "lensutils.py": "ff55e73cef5af381456a1730bd5d5270b092d1c728fdfb7ffde94bbf2d3e7560",
    "HE0435_Ddt_AO+HST.dat": "f710c5001b2cb0b31909924ac37a5f29298904a79b2c00472df41eb6a3f440da",
    "J1206_final.csv": "bda60de628658ec43e95a812b8c43b9003acc51ede2b8fb745ce1b3c0acb8dab",
    "PG1115_AO+HST_Dd_Ddt.dat": "4f88ce31b7e0c33aee8cc618e8dabd3c2c6fc1e7f458d221a1e11cb5b848091d",
    "RXJ1131_AO+HST_Dd_Ddt.dat": "9183ff074f0d514dd12c3a3dd94a0a5dc60f96447a21084ff10d67147822f96d",
    "wfi2033_dt_bic.dat": "fb0dc9af101f99ab57bcd1eb3fa38c08937dffa5569479079b6487324e211ad9",
}
NAMES = ("B1608", "J1206", "RXJ1131", "PG1115", "HE0435", "WFI2033")
ZL = np.array([0.6304, 0.745, 0.295, 0.311, 0.4546, 0.6575])
ZS = np.array([1.394, 1.789, 0.654, 1.722, 1.693, 1.662])
LAM = np.array([334.2, 4000.0])
MU = np.array([6.79671, 7.053139])
SIG = np.array([0.1836, 0.2282395])


def skewed(d):
    # Columns are D_d and D_delta_t throughout.
    with np.errstate(divide="ignore", invalid="ignore"):
        ln = np.log(d - LAM)
        cost = (
            ((ln - MU) / SIG) ** 2 + 2 * ln + 2 * np.log(SIG * np.sqrt(2 * np.pi))
        ).sum(axis=-1)
    return np.where((d > LAM).all(axis=-1), cost, np.inf)


class Kernel:
    def __init__(self, x, bins=None, weights=None):
        x = np.atleast_2d(x)
        if bins is None:
            # scipy gaussian_kde, exact Scott bandwidth and all samples
            cov = np.cov(x, rowvar=False) * len(x) ** (-2 / (x.shape[1] + 4))
            w = np.ones(len(x))
        else:
            hist, edges = np.histogramdd(x, bins=bins, weights=weights)
            nonzero = hist > 0
            centers = [0.5 * (e[:-1] + e[1:]) for e in edges]
            x = np.column_stack(
                [v[nonzero] for v in np.meshgrid(*centers, indexing="ij")]
            )
            w = hist[nonzero]
            cov = 400 * np.eye(x.shape[1])
        self.W = np.linalg.inv(np.linalg.cholesky(cov)).T
        self.x = x @ self.W
        self.y = w / (w.sum() * np.sqrt(np.linalg.det(cov * 2 * np.pi)))

    def __call__(self, d):
        a = np.asarray(d)
        q = a.reshape(-1, 2)[:, -self.W.shape[0] :] @ self.W
        out = np.empty(len(q))
        for i in range(0, len(q), max(1, 500000 // len(self.x))):
            loc = slice(i, i + max(1, 500000 // len(self.x)))
            v = cdist(q[loc], self.x, "sqeuclidean")
            base = v.min(axis=1)
            v -= base[:, None]
            v *= -0.5
            out[loc] = base - 2 * np.log(np.exp(v, out=v) @ self.y)
        return out.reshape(a.shape[:-1])


def chains(args):
    require(paper(args, "1907.04869v2", [1]), ["73.3", "1.7", "-1.8"])
    paths = {}
    for k, v in FILES.items():
        prefix = (
            "H0_inference_code/"
            if k.endswith((".py", ".ipynb"))
            else "h0licow_distance_chains/"
        )
        paths[k] = need(args, BASE, prefix + k, v)
    j = np.loadtxt(paths["J1206_final.csv"], skiprows=1, delimiter=",")[:, ::-1]
    rx = np.loadtxt(paths["RXJ1131_AO+HST_Dd_Ddt.dat"])
    pg = np.loadtxt(paths["PG1115_AO+HST_Dd_Ddt.dat"])
    he = np.loadtxt(paths["HE0435_Ddt_AO+HST.dat"])[:, None]
    w, wgt = np.loadtxt(paths["wfi2033_dt_bic.dat"], skiprows=1, delimiter=",").T
    if [len(v) for v in [j, rx, pg, he, w]] != [67570, 500000, 3626960, 300000, 693105]:
        raise ValueError("chain length")
    mask = (w > 0) & (w < 8000)
    if np.any(wgt < 0) or not all(
        np.all(np.isfinite(x)) for x in [j, rx, pg, he, w, wgt]
    ):
        raise ValueError("lens chain integrity")
    kernels = [
        skewed,
        Kernel(j),
        Kernel(rx, 80),
        Kernel(pg, 80),
        Kernel(he[1:], 400),
        Kernel(w[mask, None], 400, wgt[mask]),
    ]
    # Compare against keeping the first numeric HE row and all WFI samples.
    alternate = kernels[:4] + [Kernel(he, 400), Kernel(w[:, None], 400, wgt)]
    check = j[::1754]
    if not np.allclose(
        kernels[1](check), -2 * gaussian_kde(j.T).logpdf(check.T), atol=1e-8, rtol=0
    ):
        raise ValueError("J1206 KDE")
    u = qmc.Sobol(2, seed=67570).random_base2(19)
    b = LAM + np.exp(MU + SIG * norm.ppf(u))
    rows = []
    for i, d in enumerate([b, j, rx, pg]):
        x = d[:, 1] / ((1 + ZL[i]) * d[:, 0])
        rows.append(
            [
                NAMES[i],
                ZL[i],
                ZS[i],
                len(d),
                *np.quantile(x, [0.025, 0.16, 0.50, 0.84, 0.975]),
            ]
        )
    write(
        args.out / "lens_ratio.csv", "lens z_l z_s samples q025 q16 q50 q84 q975", rows
    )
    write(
        args.out / "lens_cuts.csv",
        "lens rows retained excluded_mass",
        [
            [NAMES[4], len(he), len(he) - 1, 1 / len(he)],
            [NAMES[5], len(w), mask.sum(), wgt[~mask].sum() / wgt.sum()],
        ],
    )
    return Lenses(kernels), Lenses(alternate)


def template(m, t):
    x, y = m.evaluate(np.r_[ZL, ZS], t)[1].reshape(2, -1)
    if not (np.all(y > x) and np.all(x > 0)):
        raise ValueError("lens geometry")
    return C * np.column_stack([x / (1 + ZL), x * y / (y - x)])


@dataclass
class Lenses:
    kernels: list

    def costs(self, T, h):
        d = T / np.asarray(h)[..., None, None]
        return np.stack([f(d[..., i, :]) for i, f in enumerate(self.kernels)], axis=-1)

    def profile(self, T, seed):
        # Whole allowed range, discarding only B1608's exactly zero-density tail.
        upper = min(150.0, *(T[0] / LAM))
        grid = np.unique(
            np.r_[
                0.001,
                np.arange(1.0, upper, 2.0),
                seed if seed < upper else 0.8 * upper,
                upper * 0.99999,
                upper,
            ]
        )
        vals = self.costs(T, grid).sum(axis=-1)
        minima = np.where((vals[1:-1] < vals[:-2]) & (vals[1:-1] < vals[2:]))[0] + 1
        if vals.argmin() == len(grid) - 1 and upper == 150.0:
            return upper, self.costs(T, upper)
        if not len(minima) or vals.argmin() in (0, len(grid) - 1):
            raise ValueError(("lens scale boundary", upper))

        def obj(h):
            return self.costs(T, h).sum()

        opts = [
            minimize_scalar(
                obj,
                method="brent",
                bracket=grid[i - 1 : i + 2],
                options={"xtol": 1e-10},
            )
            for i in minima
        ]
        r = min(opts, key=lambda v: v.fun)
        if not r.success or r.fun > vals.min() + 1e-7:
            raise ValueError(
                (
                    "lens scale not optimized",
                    T,
                    upper,
                    grid[vals.argmin()],
                    vals.min(),
                    r,
                )
            )
        return r.x, self.costs(T, r.x)


def quantiles(x, w):
    return np.interp([0.16, 0.5, 0.84], (np.cumsum(w) - w / 2) / w.sum(), x)


def calibration(lenses, args):
    m = MODELS["lcdm"]
    om = np.arange(0.0525, 0.5, 0.005)
    h = np.arange(0.125, 150, 0.25)
    total = np.full((len(om), len(h)), np.inf)
    for row, o in zip(total, om, strict=True):
        T = template(m, [70.0, o])
        domain = h < min(T[0] / LAM)
        row[domain] = lenses.costs(T, h[domain]).sum(axis=-1)
    p = np.exp(-0.5 * (total - total.min()))
    a, b = quantiles(h, p.sum(axis=0)), quantiles(om, p.sum(axis=1))
    print("U-LCDM lens marginals", a, b, flush=True)
    if np.max(abs(a - [71.5, 73.3, 75.0])) > 0.35 or abs(b[1] - 0.30) > 0.025:
        raise ValueError("lens marginal replay")
    write(
        args.out / "lens_reference.csv",
        "quantity q16 q50 q84",
        [["H0", *a], ["omega_m", *b]],
    )


def run(bench):
    args = bench.args
    lenses, alt = chains(args)
    calibration(lenses, args)
    rows, detail = [], []
    for s in MAIN:
        fits = load_results(args.out, s, "expanded", bench.panel(s, "expanded"))
        for k in dict.fromkeys(("lcdm", *fits)):
            r = fits[k]
            T = template(r.model, r.theta)
            h0 = r.theta[0]
            raw = lenses.costs(T, h0)
            h, free = lenses.profile(T, h0)
            if k == "lcdm":
                fixed_ref, free_ref = raw, free
            fixed_diff = raw - fixed_ref
            free_diff = free - free_ref
            d = T[:, 1] / ((1 + ZL) * T[:, 0])
            rows.append(
                [
                    s,
                    k,
                    ratio(r.model, r.theta),
                    h0,
                    h,
                    int(h == 150.0),
                    int(np.isfinite(raw.sum())),
                    fixed_diff.sum(),
                    free_diff.sum(),
                    *d[:4],
                ]
            )
            if k in FOCUS:
                for var, local, baseline, delta in [
                    ("fixed", h0, raw, fixed_diff),
                    ("free", h, free, free_diff),
                ]:
                    change = alt.costs(T, local)
                    for j, name in enumerate(NAMES):
                        detail.append(
                            [
                                s,
                                k,
                                var,
                                name,
                                local,
                                *T[j] / local,
                                d[j] if j < 4 else "",
                                baseline[j],
                                delta[j],
                                change[j] - baseline[j] if j >= 4 else 0,
                            ]
                        )
                print(
                    s,
                    k,
                    "lens H",
                    round(h, 3),
                    "fixed/free cost",
                    fixed_diff.sum(),
                    free_diff.sum(),
                    flush=True,
                )
        write(
            args.out / "lenses.csv",
            "sample model R fixed_H0 free_H0 upper_bound fixed_supported fixed_delta free_delta "
            + " ".join(NAMES[:4]),
            rows,
        )
        write(
            args.out / "lens_details.csv",
            "sample model scale lens H0 Dd_Mpc Ddt_Mpc ratio minus2logL delta_lcdm all_rows_shift",
            detail,
        )


if __name__ == "__main__":
    run(Bench(options()))
