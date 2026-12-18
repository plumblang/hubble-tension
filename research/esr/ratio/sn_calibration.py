"""Matched old versus recalibrated DES and internal selection tests at fixed redshift."""

import gzip
from dataclasses import dataclass

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import brentq
from scipy.stats import norm

from acceleration import MAG, TAIL, centered
from acquire import PHOTOMETRY, individual
from releases import need, options, write

# isort: split
from observations import read_sn
from surveys import loaded, metadata


@dataclass
class Catalog:
    ids: list
    z: np.ndarray
    hel: np.ndarray
    mu: np.ndarray
    cov: np.ndarray
    meta: dict

    def column(self, k, dtype=float):
        return np.array([self.meta[i][k] for i in self.ids], dtype)

    def support(self):
        return (
            (np.array([i[1] for i in self.ids]) == 10)
            & (self.z >= 0.1)
            & (self.z <= 0.706)
        )

    def weight(self, keep=None, group=None):
        use = self.support()
        if keep is not None:
            use &= keep
        if group is None:
            group = np.zeros(len(use))
        return centered(self.z, np.sqrt(np.diag(self.cov)), use, group)

    def contrast(self, w):
        t = np.log1p(self.z)
        coasting = MAG * (np.log(t) + np.log1p(self.hel))
        return (
            w @ (self.mu - coasting),
            np.sqrt(w @ self.cov @ w),
            w @ t,
            -w @ self.column("biasCor_mu"),
        )


def catalogs(args):
    light, matches, dove, _, _, stat = [need(args, *row) for row in PHOTOMETRY]
    tab = metadata(light)
    ids = list(tab)
    n = len(tab)

    def col(name):
        return np.array([float(tab[i][name]) for i in ids])

    with gzip.open(stat, "rt") as f:
        if int(f.readline()) != n or n != 1829:
            raise ValueError("old count")
        raw = np.fromstring(f.read(), sep=" ").reshape(n, n)
    if abs(raw - raw.T).max() > 1.0e-8:
        raise ValueError("old covariance")
    C = 0.5 * (raw + raw.T) + np.diag(col("MUERR_FINAL") ** 2)
    np.linalg.cholesky(C)
    old = Catalog(ids, col("zHD"), col("zHEL"), col("MU"), C, metadata(matches))
    s = read_sn(args.cache)["des"]
    U = solve_triangular(s.W, np.eye(len(s.z)))
    new = Catalog(
        list(zip(s.cid, s.survey, strict=True)),
        s.z,
        s.hel,
        s.y,
        U @ U.T,
        metadata(dove),
    )
    for d in [old, new]:
        if (
            set(d.ids) != set(d.meta)
            or len(d.meta) != len(d.ids)
            or not np.array_equal(d.column("MU"), d.mu)
            or np.max(abs(d.z - d.column("zHD"))) > 1e-7
        ):
            raise ValueError("metadata alignment")
    return old, new


def selections(d):
    yield "all", d.weight()
    field = d.column("FIELD", str)
    deep = np.array([("X3" in t) or ("C3" in t) for t in field])
    region = np.array([v[0] for v in field])
    single = np.array(["+" not in s for s in field])
    mass = d.column("HOST_LOGMASS")
    color = d.column("c")
    stretch = d.column("x1")
    prob = 1 - d.column("PROBCC_BEAMS")
    for label, cut in [
        ("deep", deep),
        ("shallow", ~deep),
        ("single", single),
        ("mass_low", (mass > 0) & (mass < 10)),
        ("mass_high", mass >= 10),
        ("blue", color < 0),
        ("red", color >= 0),
        ("slow", stretch >= 0),
        ("fast", stretch < 0),
        ("high_Ia", prob >= 0.95),
        ("high_Ia99", prob >= 0.99),
    ]:
        yield label, d.weight(cut)
    for name in ("C", "S", "X", "E"):
        yield "without_" + name, d.weight(region != name)
        yield "only_" + name, d.weight(region == name)
    yield "by_field", d.weight(group=field)
    yield "by_sample", d.weight(group=d.column("IDSAMPLE"))
    signs = (color >= 0).astype(int) + 2 * (stretch >= 0) + 4 * (mass >= 10)
    yield "by_host_lightcurve", d.weight(mass > 0, signs)
    labels = np.array([f"{f}_{k}" for f, k in zip(field, signs, strict=True)])
    yield "by_all", d.weight(mass > 0, labels)


def curvature(d, w, crit):
    # q >= 0 and Omega_k <= K imply that D_M/S_K(t) cannot rise.
    t = np.log1p(d.z)
    c, s, *_ = d.contrast(w)

    def offset(k):
        if k == 0:
            return 0.0
        u = t * np.sqrt(k)
        return MAG * w @ np.log(np.sinh(u) / u)

    edge = (
        brentq(lambda k: c - offset(k) - crit * s, 0.0, 30.0) if c > crit * s else 0.0
    )
    for k in [0.0, 0.05, 0.1, 0.2, 0.5, 1.0, edge]:
        v = c - offset(k)
        yield k, edge, v, s, v / s, v - crit * s


def run(args):
    old, d = catalogs(args)
    old_live = old.support()
    live = d.support()
    lookup = {k: i for i, k in enumerate(old.ids) if old_live[i]}
    match = [
        (lookup[k], j)
        for j, k in enumerate(d.ids)
        if k in lookup
        and live[j]
        and max(abs(d.z[j] - old.z[lookup[k]]), abs(d.hel[j] - old.hel[lookup[k]]))
        <= 0.001 + 1.0e-12
    ]
    i, j = np.array(match).T

    def mask(n, idx):
        v = np.zeros(n, bool)
        v[idx] = True
        return v

    same = mask(len(d.z), j)
    other = mask(len(old.z), i)
    w = d.weight(same)
    w0 = old.weight(other)
    align = np.zeros_like(w0)
    align[i] = w[j]
    # The same signed contrast must be ordered in each of the two releases.
    if np.min(np.cumsum(align[np.argsort(old.z)][::-1])) < -1e-12:
        raise ValueError("matched order")
    rows = []
    scenarios = [
        ("y5", old, old.weight()),
        ("y5_matched", old, w0),
        ("y5_reweighted", old, align),
        ("dovekie_matched", d, w),
        ("dovekie", d, d.weight()),
    ]
    for label, v, u in scenarios:
        c, s, dt, b = v.contrast(u)
        rows.append([label, np.count_nonzero(u), c, s, c / s, dt, b, c - b, u @ v.mu])
    write(
        args.out / "release_check.csv",
        "case n contrast sigma Z delta_t minus_bias remainder magnitude",
        rows,
    )
    write(
        args.out / "release_members.csv",
        "old new id old_z new_z old_weight shared_weight",
        [[a, b, d.ids[b][0], old.z[a], d.z[b], w0[a], w[b]] for a, b in match],
    )
    choices = list(selections(d))
    N = 86 + len(choices) + len(scenarios)
    crit = norm.isf(TAIL / N)
    covs, parts, curves = [], [], []
    all_w = np.array([wk for _, wk in choices])
    labels = [need(args, *entry).stem for entry in individual()]
    for name in ["STATONLY", *labels, "STAT+SYS"]:
        U = loaded(args.cache, name + ".npz", len(d.z))
        sd = np.linalg.norm(solve_triangular(U.T, all_w.T, lower=True), axis=0)
        if name == "STATONLY":
            stat = sd.copy()
        for (k, wk), width, base in zip(choices, sd, stat, strict=True):
            excess = width**2 - base**2
            covs.append([k, name, width, excess])
    for k, wk in choices:
        c, s, dt, b = d.contrast(wk)
        value = c - crit * s
        parts.append(
            [k, np.count_nonzero(wk), c, s, c / s, dt, b, c - b, N, crit, value]
        )
        if k in ("all", "by_field", "by_all", "high_Ia99"):
            curves.extend([[k, crit, *row] for row in curvature(d, wk, crit)])
    write(
        args.out / "selection_check.csv",
        "case n contrast sigma Z delta_t minus_bias remainder count cutoff excess",
        parts,
    )
    write(args.out / "calibration_noise.csv", "case cov sigma var_minus_stat", covs)
    write(
        args.out / "curvature.csv",
        "case cutoff upper limiting_upper contrast sigma Z excess",
        curves,
    )
    print("objects", live.sum(), old_live.sum(), len(match), "simultaneous", N, crit)


if __name__ == "__main__":
    run(options())
