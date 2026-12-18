"""Audit the split forest Table 2 using PolyChord weights and the figure releases."""

import csv
from dataclasses import dataclass
from io import BytesIO
from zipfile import ZipFile

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

from direct import fieller
from high_inputs import archive
from high_pairs import SPLIT_Z, bands, split
from published_shapes import aspect
from releases import options, write

TAGS = ("0.0_2.25", "2.25_2.6", "2.6_10.0")
EXTRACT = {"combined": "lyaxlya_lyaxqso", "auto": "lyaxlya", "cross": "lyaxqso"}
Z = SPLIT_Z[-1]
AXES = ("ap", "at")


def fid(z):
    # Only undo Eq. (3.1) in the authors' distance convention (Fig. 11).
    # Every actual fit retains a free scale.
    def r(t):
        return 1 / np.sqrt(1 + 0.3153 * ((1 + t) ** 3 - 1))

    return (299792.458 / 67.36 / 147.09) * np.array([r(z), quad(r, 0, z)[0]])


def records(zp, key):
    lines = zp.read(key + ".csv").decode().splitlines()
    reader = csv.DictReader(row for row in lines if row and not row.startswith("#"))
    data = list(reader)
    if len(set(reader.fieldnames)) != len(reader.fieldnames) or not data:
        raise ValueError(key)
    return data


@dataclass
class Distances:
    label: str
    y: np.ndarray
    c: np.ndarray

    def __post_init__(self):
        if self.y.shape != (2,) or self.c.shape != (2, 2) or np.min(self.y) <= 0:
            raise ValueError(self.label)
        if not np.allclose(self.c, self.c.T, rtol=1.0e-12, atol=1.0e-13):
            raise ValueError("covariance")
        np.linalg.cholesky(self.c)

    @property
    def F(self):
        h, m = self.y
        return m / h

    @property
    def limits(self):
        return fieller(self.y[::-1], self.c[::-1, ::-1], 9.0)

    def pull(self, f):
        v = np.array([f, -1.0])
        return (v @ self.y) / np.sqrt(v @ self.c @ v)

    @classmethod
    def from_row(cls, r):
        a, b, c, d, e = [float(r[k]) for k in ("U", "V", "var_U", "cov", "var_V")]
        return cls(r["extraction"], np.array([a, b]), np.array([[c, d], [d, e]]))


def chain(zp, label, i):
    key = "chains/bao/" + EXTRACT[label] + "-z_" + TAGS[i]
    axes = [
        r.split()[0]
        for r in zp.read(key + ".paramnames").decode().splitlines()
        if r.strip()
    ]
    if tuple(axes[:2]) != AXES:
        raise ValueError(key)
    a = np.loadtxt(BytesIO(zp.read(key + ".txt")))
    if a.shape[1] != len(axes) + 2 or np.any(~np.isfinite(a)) or np.any(a[:, 0] < 0):
        raise ValueError(key)
    w = a[:, 0] / a[:, 0].sum()
    u = a[:, 2:4]
    if np.min(u) <= 0 or np.max(u) > 2:
        raise ValueError(key)
    y = w @ u
    c = ((u - y).T * w) @ (u - y)
    ref = fid(SPLIT_Z[i])
    h = Distances(label, ref * y, c * np.outer(ref, ref))
    return h, w, ref * u, y, c


def fit_cov(zp, i):
    rows = records(zp, "chains/bao/fig04_baseline_z_" + TAGS[i] + "_meancov")
    if tuple(d["parameter"] for d in rows[:2]) != AXES:
        raise ValueError("minimization axes")
    par = np.array([float(r["value"]) for r in rows[:2]])
    cov = np.array([[float(r["cov_" + k]) for k in AXES] for r in rows[:2]])
    ref = fid(SPLIT_Z[i])
    return Distances("minimum", par * ref, cov * np.outer(ref, ref))


def variants(args):
    with ZipFile(archive(args, "chains_bao.zip")) as zp:
        for label in EXTRACT:
            yield chain(zp, label, 2)[0]
        yield fit_cov(zp, 2)
    for s, name in [(0.94, "upper_width"), (1.02, "symmetrized"), (1.1, "lower_width")]:
        sig = np.array([0.17, s])
        yield Distances(
            name,
            np.array([7.22, 40.61]),
            np.outer(sig, sig) * np.array([[1.0, -0.49], [-0.49, 1.0]]),
        )


def quantile(x, w, p):
    j = np.argsort(x)
    return np.interp(p, np.cumsum(w[j]) - 0.5 * w[j], x[j])


def power(z, y, c):
    # Profile a common amplitude in linear distance coordinates.
    W = np.linalg.inv(c)

    def loss(n):
        r = (1 + z) ** (-n)
        a = (r @ W @ y) / (r @ W @ r)
        v = y - a * r
        return v @ W @ v

    best = minimize_scalar(loss, method="bounded", bounds=(0.0, 4.0)).x
    a, b = (
        brentq(lambda n: loss(n) - loss(best) - 1, u, v)
        for u, v in [(0, best), (best, 4.0)]
    )
    return best, loss(best), a, b


def sample_stats(args, data, shapes):
    rows, edges = [], []
    for i, z in enumerate(SPLIT_Z):
        for label in EXTRACT:
            h, w, u, y, c = chain(data, label, i)
            f = u[:, 1] / u[:, 0]
            mean = w @ f
            corr = c[1, 0] / np.sqrt(c[0, 0] * c[1, 1])
            rows.append(
                [
                    z,
                    label,
                    len(w),
                    1 / (w @ w),
                    *y,
                    *np.sqrt(c.diagonal()),
                    corr,
                    *fid(z),
                    *h.y,
                    h.c[0, 0],
                    h.c[0, 1],
                    h.c[1, 1],
                    *np.sqrt(h.c.diagonal()),
                    h.F,
                    *h.limits,
                    mean,
                    np.sqrt(w @ (f - mean) ** 2),
                    *quantile(f, w, [0.00135, 0.025, 0.16, 0.5, 0.84, 0.975, 0.99865]),
                ]
            )
            if label == "combined":
                if max(abs(h.y - [split(args)[i].y, [37.21, 40.64, 40.61][i]])) > 0.006:
                    raise ValueError(
                        "check rounded published redshifts and distance convention"
                    )
                if abs(corr - [-0.469, -0.467, -0.490][i]) > 0.001:
                    raise ValueError("posterior axis correlation")
                if abs(np.sqrt(h.c[0, 0]) - split(args)[i].sigma) > 0.0051:
                    raise ValueError("posterior radial dispersion")
            for k, (a, b) in shapes.items():
                lo, hi = aspect(k, a, z), aspect(k, b, z)
                tail = w[f >= lo]
                edges.append(
                    [
                        z,
                        label,
                        k,
                        lo,
                        hi,
                        h.pull(lo),
                        h.pull(hi),
                        tail.sum(),
                        tail.sum() ** 2 / (tail @ tail)
                        if tail.sum() > 1.0e-130
                        else 0.0,
                        w[f <= hi].sum(),
                    ]
                )
    write(
        args.out / "high_chains.csv",
        "z extraction n neff par perp sd_par sd_perp rho fid_U fid_V U V var_U cov var_V sU sV F_of_mean F_min F_max mean_F sd_F q00135 q025 q16 median q84 q975 q99865",
        rows,
    )
    write(
        args.out / "high_tail.csv",
        "z extraction model F_min F_max pull_min pull_max above_min tail_neff below_max",
        edges,
    )


def shifts(args, data, base, shapes):
    rows = []
    for d in records(data, "data/fig04_robustness_shifts"):
        i = int(d["zbin"]) - 1
        z = SPLIT_Z[i]
        h = base[i]
        ref = fid(z)
        y = h.y + ref * np.array(
            [float(d["delta_alpha_" + k]) for k in ("par", "perp")]
        )
        sig = ref * np.array([float(d["sigma_alpha_" + k]) for k in ("par", "perp")])
        rho = h.c[0, 1] / np.sqrt(np.prod(np.diag(h.c)))
        alt = Distances(
            "variant", y, np.outer(sig, sig) * np.array([[1.0, rho], [rho, 1.0]])
        )
        for k, (a, b) in shapes.items():
            f = np.clip(alt.F, aspect(k, a, z), aspect(k, b, z))
            worst = (y[0] * f - y[1]) / (sig[0] * f + sig[1])
            rows.append(
                [
                    z,
                    d["variation"],
                    k,
                    *y,
                    *sig,
                    rho,
                    alt.F,
                    alt.F - h.F,
                    f,
                    alt.pull(f),
                    worst,
                ]
            )
    write(
        args.out / "high_shifts.csv",
        "z variation model U V sU sV assumed_rho F change_F closest inherited_pull worst_rho_pull",
        rows,
    )


def mock_stats(args, data, shapes):
    rows = []
    samples = records(data, "data/fig07_mock_scatter")
    for i, z in enumerate(SPLIT_Z):
        for label in ("colore_ql", "saclay"):
            u = np.array(
                [
                    [
                        float(r[k])
                        for k in (
                            "alpha_par",
                            "alpha_perp",
                            "sigma_alpha_par",
                            "sigma_alpha_perp",
                        )
                    ]
                    for r in samples
                    if int(r["zbin"]) == i + 1 and r["suite"] == label
                ]
            )
            if len(u) != {"colore_ql": 300, "saclay": 100}[label]:
                raise ValueError("mock count")
            y, v = u[:, :2], u[:, 2:]
            a = y.mean(axis=0)
            pull = ((y - a) / v).std(axis=0, ddof=1)
            ratio = y[:, 1] / y[:, 0]
            for k, (left, right) in shapes.items():
                f = np.clip(
                    [3.96, 4.91, 5.63][i], aspect(k, left, z), aspect(k, right, z)
                )
                # Conditional multiplicative transport of the measured residuals.
                factor = [3.96, 4.91, 5.63][i] / f
                rows.append(
                    [
                        label,
                        z,
                        k,
                        len(y),
                        *a,
                        *pull,
                        np.corrcoef(y.T)[0, 1],
                        ratio.mean(),
                        ratio.std(ddof=1),
                        f,
                        factor,
                        np.sum(ratio <= factor),
                    ]
                )
    write(
        args.out / "high_mocks.csv",
        "suite z model n par perp width_par width_perp rho mean_ratio sd_ratio closest factor lower_count",
        rows,
    )


def bins(args, data):
    z, y, sig = np.array(
        [
            [float(d[k]) for d in records(data, "data/fig11_eds_measurements")]
            for k in ("z_eff", "DH_over_rd", "sigma_DH_over_rd")
        ]
    )
    if not np.array_equal(
        np.c_[z, y, sig], np.array([[e.z, e.y, e.sigma] for e in split(args)])
    ):
        raise ValueError("Figure 11")
    curve = records(data, "data/fig11_eds_curves")
    if (
        max(
            abs(fid(float(r["z"]))[0] - float(r["DH_over_rd_lcdm_fiducial"]))
            for r in curve
        )
        > 1.0e-4
    ):
        raise ValueError("reference conversion")
    corr = records(data, "data/figA1_alpha_bincorr_rho")
    points = records(data, "data/figA1_alpha_bincorr_scatter")
    c = np.eye(3)
    checked = []
    for r in corr:
        x, t = (int(r[k]) - 1 for k in ("bin_x", "bin_y"))
        pairs = np.array(
            [
                [float(d["value_x"]), float(d["value_y"])]
                for d in points
                if all(d[k] == r[k] for k in ["bin_x", "bin_y", "parameter"])
            ]
        )
        v = np.corrcoef(pairs.T)[0, 1]
        if len(pairs) != 300 or abs(v - float(r["rho"])) > 5.0e-5:
            raise ValueError(("cross bin", len(pairs), v, r))
        if r["parameter"] == "alpha_par":
            c[x, t] = c[t, x] = float(r["rho"])
        checked.append(
            [r["parameter"], z[x], z[t], r["rho"], r["sigma_rho"], v, len(pairs)]
        )
    write(
        args.out / "high_correlations.csv",
        "parameter low high reported bootstrap_sd recomputed mocks",
        checked,
    )
    rows = []
    ref = np.array(list(map(fid, z)))[:, 0]
    for tag, C in [
        ("diagonal", np.eye(3)),
        ("figA", c),
        ("eqA1", np.array([[1.0, 0, 0.01], [0, 1.0, 0], [0.01, 0, 1.0]])),
    ]:
        cov = C * np.outer(sig, sig)
        for case, vals in [("table", y), ("fiducial", ref)]:
            rows.append([tag, case, *power(z, vals, cov)])
    write(args.out / "high_slope.csv", "covariance input exponent cost lo1 hi1", rows)


def run(args):
    shapes = bands(args.out)
    with ZipFile(archive(args, "chains_bao.zip")) as data:
        sample_stats(args, data, shapes)
        base = [fit_cov(data, i) for i in range(3)]
    with ZipFile(archive(args, "data.zip")) as data:
        bins(args, data)
        shifts(args, data, base, shapes)
        mock_stats(args, data, shapes)


if __name__ == "__main__":
    run(options())
