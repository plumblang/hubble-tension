"""Distance-relation stress tests. No released quasar or HII distance moduli enter."""

import hashlib
import time
from copy import copy
from dataclasses import dataclass
from urllib.error import URLError
from urllib.request import urlopen

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree

from joint import MAIN, Bench, load_results
from releases import FOCUS, need, options, paper, pinned, require, write

# isort: split

VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F642%2FA150&-out.all&-out.max=3000"
PIN = "d4b2ad01ce6d0db51555754386c8010c45c8ba61e6cd85aab4b171042a406c52"
ROOT = "https://raw.githubusercontent.com/blackdragonae/hiigs/037ff35d2478098a611423a4892464546c658bc0/"
CAT = "d037d162468ffaa57507468c7957ebc48ebd5932e42ab084be4c45eb967776c9"
CODE = "d5c86695c32da1ed91f74d26314a16e1ec39770c4fe57858b815c889c4bfb063"


def canonical(raw):
    # Omit the dynamic request timestamp, SIMBAD and already calibrated distances.
    data = raw.splitlines()
    head = (
        b"recno\tName\tRAJ2000\tDEJ2000\tz\tlogFUV\te_logFUV\tlogFX\te_logFX\tGroup\t"
    )
    if len([r for r in data if r.startswith(head)]) != 1:
        raise ValueError("VizieR heading")
    rows = [
        line.split(b"\t")[:10]
        for line in data
        if line.split(b"\t", 1)[0].strip().isdigit()
    ]
    if len(rows) != 2421 or len({v[1] for v in rows}) != 2421:
        raise ValueError("Lusso sample")
    return b"\n".join(b"\t".join(x.strip() for x in r) for r in rows) + b"\n"


def lusso(args):
    path = args.cache / "lusso.tsv"
    if not args.offline and not path.exists():
        for i in range(3):
            try:
                with urlopen(VIZIER, timeout=120) as src:
                    data = canonical(src.read(1000000))
                break
            except (URLError, TimeoutError):
                if i == 2:
                    raise
                time.sleep(2**i)
        if hashlib.sha256(data).hexdigest() != PIN:
            raise ValueError("VizieR table changed")
        path.write_bytes(data)
    pinned(path, PIN)
    if "ﬁxed cosmology" not in paper(
        args, "2008.08586v1", [11]
    ) or "redshift evolution" not in paper(args, "2612.07714v1", [1]):
        raise ValueError("quasar selection and evolution")
    return np.loadtxt(path, delimiter="\t", usecols=[0, *range(2, 10)]).T


@dataclass
class Data:
    name: str
    ids: np.ndarray
    group: np.ndarray
    z: np.ndarray
    x: np.ndarray
    y: np.ndarray
    sx: np.ndarray
    sy: np.ndarray
    sz: np.ndarray
    k: int

    def __post_init__(self):
        a = np.column_stack(
            [self.ids, self.group, self.z, self.x, self.y, self.sx, self.sy, self.sz]
        )
        if not (
            np.isfinite(a).all()
            and np.all(self.z > 0)
            and np.all(self.z <= 2.5)
            and np.min(a[:, 5:]) >= 0
            and len(set(self.ids)) == len(a)
        ):
            raise ValueError(self.name)

    def inputs(self, m, t):
        r, I = m.evaluate(self.z, t)
        d = 2 * np.log10((1 + self.z) * I)
        e = 2 * self.sz * (r / I + 1 / (1 + self.z)) / np.log(10)
        return self.x + self.k * d, self.y + d, e

    def design(self, level):
        survey = (self.group[:, None] == np.unique(self.group)).astype(float)
        if level == "common":
            return np.ones((len(self.z), 1))
        if level == "group":
            return survey
        if level == "drift":
            return np.column_stack([survey, np.log10(1 + self.z)])
        raise ValueError(level)


def inputs(args):
    i, ra, dec, z, x, sx, y, sy, g = lusso(args)
    ok = z <= 2.5
    qs = Data(
        "qso",
        i[ok],
        g[ok],
        z[ok],
        x[ok] + 27.5,
        y[ok] + 31,
        sx[ok],
        sy[ok],
        z[ok] * 0,
        1,
    )
    a, d = np.deg2rad(ra[ok]), np.deg2rad(dec[ok])
    pos = np.column_stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)])
    close = sorted(cKDTree(pos).query_pairs(2 * np.sin(np.deg2rad(2 / 3600) / 2)))
    write(
        args.out / "qso_matches.csv",
        "i j z_i z_j",
        [[int(qs.ids[i]), int(qs.ids[j]), qs.z[i], qs.z[j]] for i, j in close],
    )
    require(paper(args, "2105.04025v1", [9]), ["181"])
    require(paper(args, "2607.14254v2", [1]), ["243"])
    code = need(args, ROOT, "mch2gv79.py", CODE).read_text()
    if "LSL = 1.83 " not in code or "ix = np.where((vx - vxErr) <= LSL)" not in code:
        raise ValueError("HII dispersion cut")
    i, x, y, z, sx, sy, sz, g = np.loadtxt(
        need(args, ROOT, "dat/indat/Union2020v16.dat", CAT)
    ).T
    # The first group has distance moduli rather than redshifts.
    include = (g > 0) & (x - sx <= 1.83)
    good = include & (z <= 2.5)
    if (sum(g == 0), sum(include), sum(good), sum(ok)) != (36, 181, 180, 2195):
        raise ValueError("sample selection")
    hi = Data(
        "hii",
        i[good],
        g[good],
        z[good],
        x[good] - 1.6,
        y[good] + 15,
        sx[good],
        sy[good],
        sz[good],
        0,
    )
    rows = []
    for data in [hi, qs]:
        for b in np.unique(data.group):
            w = data.group == b
            rows.append(
                [
                    data.name,
                    int(b),
                    sum(w),
                    min(data.z[w]),
                    max(data.z[w]),
                    sum(w & (data.z < 1)),
                    sum(w & (abs(data.z - 0.7) < 0.1)),
                    sum(w & (abs(data.z - 1.5) < 0.1)),
                ]
            )
    write(
        args.out / "flux_samples.csv",
        "data group n zmin zmax below_one near_low near_high",
        rows,
    )
    return hi, qs


class Relation:
    def __init__(self, d, values, level="common", slice_=slice(None)):
        self.d = d
        self.k = d.k
        self.x, self.y, self.e = (v[slice_] for v in values)
        self.sx2 = d.sx[slice_] ** 2
        self.sy2 = d.sy[slice_] ** 2
        self.B = d.design(level)[slice_]
        if np.linalg.matrix_rank(self.B) < self.B.shape[1]:
            raise ValueError("unidentified calibration")

    def cost(self, p, details=False):
        slope, sigma = p[:2]
        v = (
            self.sy2
            + slope**2 * self.sx2
            + (1 - self.k * slope) ** 2 * self.e**2
            + sigma**2
        )
        w = 1.0 / v
        y = self.y - slope * self.x
        B = self.B
        beta = np.linalg.solve((B.T * w) @ B, (w * y) @ B)
        resid = y - B @ beta
        loss = resid @ (w * resid) + np.sum(np.log(v))
        if details:
            return loss, beta, resid, v
        dv = w * (1.0 - w * resid**2)
        ds = 2 * (slope * self.sx2 - self.k * (1 - self.k * slope) * self.e**2)
        grad = np.array([dv @ ds - 2 * self.x @ (w * resid), 2 * sigma * dv.sum()])
        return loss, grad

    def fit(self):
        # Wide finite box. Keep active endpoints visible.
        box = [(0.0, 1.5 if self.k else 10.0), (0.001, 2.0)]
        start = [0.60 if self.k else 5.0, 0.22]
        opt = minimize(
            self.cost,
            start,
            jac=True,
            method="L-BFGS-B",
            bounds=box,
            options={"ftol": 1e-13, "gtol": 1e-8, "maxls": 40},
        )
        if not opt.success:
            refined = minimize(
                self.cost,
                opt.x,
                jac=True,
                method="SLSQP",
                bounds=box,
                options={"ftol": 1e-12, "maxiter": 200},
            )
            if not refined.success or refined.fun > opt.fun + 1e-8:
                raise ValueError((self.d.name, opt, refined))
            opt = refined
        loss, beta, resid, v = self.cost(opt.x, True)
        bound = np.any(np.min(abs(opt.x[:, None] - np.array(box)), axis=1) < 1e-7)
        return loss, *opt.x, beta, resid, v, int(bound)

    def predict(self, mask):
        # Train on the complement, propagate the shared slope and zero-point fit.
        # The variance, including intrinsic scatter, is fixed at the training estimate.
        train = ~mask
        trainfit = copy(self)
        for k in ("x", "y", "e", "sx2", "sy2", "B"):
            setattr(trainfit, k, getattr(self, k)[train])
        _, b, s, alpha, _, var, _ = trainfit.fit()
        X = np.column_stack([np.ones(len(mask)), self.x])
        U = X[train]
        cov = np.linalg.inv((U.T / var) @ U)
        A = X[mask]
        _, _, _, v = self.cost([b, s], True)
        w = 1 / v[mask]
        r = self.y[mask] - A @ np.r_[alpha, b]
        corr = np.linalg.inv(np.linalg.inv(cov) + (A.T * w) @ A)

        def whiten(z):
            return w * (z - A @ (corr @ (A.T @ (w * z))))

        wc = whiten(np.ones(sum(mask)))
        pull = r @ wc / np.sqrt(wc.sum())
        return [
            sum(train),
            sum(mask),
            b,
            s,
            alpha[0],
            np.sqrt(cov[1, 1]),
            r @ whiten(r),
            r @ wc / wc.sum(),
            1 / np.sqrt(wc.sum()),
            pull,
        ]


def run(b):
    args = b.args
    hi, qs = inputs(args)
    records, focus, checks = [], [], []
    for s in MAIN:
        fits = load_results(args.out, s, "expanded", b.panel(s, "expanded"))
        for d in (hi, qs):
            ref = {}
            for k in dict.fromkeys(("lcdm", *fits)):
                fit = fits[k]
                values = d.inputs(fit.model, fit.theta)
                key = [s, k, d.name]
                costs = []
                for level in ("common", "group", "drift"):
                    fitrel = Relation(d, values, level)
                    q, slope, sigma, beta, _, _, edge = fitrel.fit()
                    if k == "lcdm":
                        ref[level] = q
                    if costs and q > costs[-1] + 1e-5:
                        raise ValueError(("nested likelihood", key, q, costs))
                    costs.append(q)
                    records.append(
                        [
                            *key,
                            level,
                            q,
                            q - ref[level],
                            costs[0] - q,
                            slope,
                            sigma,
                            edge,
                        ]
                    )
                    if k in FOCUS:
                        focus.append([*records[-1], *beta, *([""] * (6 - len(beta)))])
                if k in FOCUS:
                    cuts = (
                        {"high": d.z >= 1.0, "high_host_cut": d.z >= 1.5}
                        if d.k
                        else {"distant": d.group > 1}
                    )
                    for tag, mask in cuts.items():
                        ok = (
                            d.z >= 0.7
                            if tag == "high_host_cut"
                            else np.ones(len(mask), bool)
                        )
                        r = Relation(d, values, slice_=ok)
                        checks.append([*key, tag, *r.predict(mask[ok])])
            print(
                s,
                d.name,
                "Lambda common minus group + drift",
                ref["common"] - ref["drift"],
                flush=True,
            )
    heading = "sample model data relation minus2logL delta_lcdm common_excess slope scatter active"
    write(args.out / "fluxes.csv", heading, records)
    write(args.out / "flux_focus.csv", heading + " b1 b2 b3 b4 b5 b6", focus)
    write(
        args.out / "flux_forecast.csv",
        "sample model data test n_train n_test slope scatter intercept se_slope chi2_pred offset se_offset pull",
        checks,
    )


if __name__ == "__main__":
    run(Bench(options()))
