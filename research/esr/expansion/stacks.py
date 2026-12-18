"""DESI-DR1 TMJ age replay, within-group contrasts and disconnected clock tests."""

import csv
import io
import pickletools
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
from astropy.io import fits
from scipy.stats import gaussian_kde

from histories import T, W
from observations import HERE, K, fetch, options, write
from search import Study, PANELS
from validation import PROBES, results

BASE = "https://raw.githubusercontent.com/caalvarez1999/DESI-DR1-LRGs/b380d40ad6da8900be94e2c7f3aec174f431eb01/"
ALVAREZ_K = 978.5641806189751
BASELINE = ("ALVAREZ", "PLANCK", 150)
GROUPS = (200225, 225250, 250280, 280320, 320355, 355400)


def inputs(args):
    with (HERE / "tmj.csv").open() as f:
        files = list(csv.DictReader(f))
    if len(files) != 400 or len({Path(r["path"]).name for r in files}) != 400:
        raise ValueError("incomplete TMJ manifest")

    def download(row):
        if args.offline and not (args.cache / Path(row["path"]).name).is_file():
            raise FileNotFoundError(row["path"])
        fetch(args.cache, BASE, row["path"], row["sha256"])

    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(download, files))


def load(cache, config):
    relation, cosmology, sn = config
    arrays = []
    for v in GROUPS:
        file = f"posteriorsDESI_TMJ_custom250924b_vd{v}_SN{sn:03d}_{relation}_{cosmology}.fits"
        with fits.open(cache / file, memmap=False) as h:
            a = h["METADATA"].data
            b = h["TMJ"].data
            if not np.array_equal(a["stack"], b["stack"]):
                raise ValueError("mismatched indices")
            ids = [int(re.search(r"stack(\d+)\.fits", s).group(1)) for s in a["stack"]]
            arrays.append(
                np.rec.fromarrays(
                    [
                        np.repeat(v, len(a)),
                        ids,
                        a["ngals"],
                        a["z1"],
                        a["dz1"],
                        b["t"],
                        b["dt"],
                        b["dt_low"],
                        b["dt_up"],
                        b["valid"],
                    ],
                    names="group,index,count,z,dz,t,dt,low,high,valid",
                )
            )
    return np.concatenate(arrays).view(np.recarray)


def cuts(a, mode="release"):
    mask = (a.valid > 0) & (a.dz < 0.01)
    with np.errstate(invalid="ignore", divide="ignore"):
        mask &= a.z / a.dz > 50
        if mode != "no_age_cut":
            mask &= (a.t / a.dt > 5) & (a.dt < 1)
    if mode != "sixth":
        mask &= a.group < 355400
    if mode == "chain_reconstruction":
        mask &= ~((a.group == 320355) & (a.index == 54))
    if mode == "above250":
        mask &= a.group >= 250280
    if mode == "above280":
        mask &= a.group >= 280320
    if mode == "below280":
        mask &= a.group < 280320
    if not np.all((a.dt[mask] > 0) & np.isfinite(a.t[mask])):
        raise ValueError("unusable TMJ ages")
    return mask


def trace(a, cache, out):
    with fits.open(cache / "stackstosinglegalaxies.fits") as h:
        data = h["STACKS"].data
        by_name = {s["stack"]: s["targetids"] for s in data}
        ids = np.concatenate(data["targetids"])
        if len(by_name) != 394 or len(np.unique(ids)) != len(ids) or len(ids) != 323021:
            raise ValueError("target membership")
        use = cuts(a)
        rows = []
        for r, flag in zip(a, use, strict=True):
            name = f"vd{r.group}_stack{r.index:04d}"
            if r.group != 355400 and len(by_name[name]) != r["count"]:
                raise ValueError(name)
            rows.append(
                [
                    name,
                    r["count"],
                    r.z,
                    r.dz,
                    r.t,
                    r.dt,
                    r.low,
                    r.high,
                    int(r.valid),
                    int(flag),
                ]
            )
        if sum(use) != 201 or sum(a["count"][use]) != 214932:
            raise ValueError(sum(a["count"][use]))
    write(
        out / "stack_selection.csv",
        "stack galaxies z dz t dt low high valid used",
        rows,
    )


def published(raw, covbytes):
    # Two raw little-endian double buffers, no executing a Python pickle.
    if (
        not raw.startswith(b"\x93NUMPY\x01\x00")
        or int.from_bytes(raw[8:10], "little") != 118
    ):
        raise ValueError("unexpected object array")
    operations = list(pickletools.genops(raw[128:]))
    if [v for op, v, _ in operations if op.name == "BINUNICODE"] != [
        "O8",
        "|",
        "z",
        "f8",
        "<",
        "H",
    ]:
        raise ValueError("unknown fields")
    z, h = [np.frombuffer(v, "<f8") for op, v, _ in operations if op.name == "BINBYTES"]
    cov = np.load(io.BytesIO(covbytes), allow_pickle=False)
    if (
        cov.shape != (45, 45)
        or not np.allclose(cov, cov.T)
        or len(h) != 45
        or not np.allclose(z, np.arange(36, 81) / 100)
    ):
        raise ValueError("stack product axes")
    return z, h, cov


def replay(a, cache, out):
    # The authors pass dt directly into the Gaussian, even though this column
    # spans the entire 16th--84th percentile range. No pickle deserialization.
    if not np.allclose(a.dt, a.low + a.high, atol=1e-9, rtol=0):
        raise ValueError("age error convention")
    z0 = np.median(a.z)
    y = (a.z - z0) / (1 + z0)
    with ZipFile(cache / "HA26.zip") as f:
        keys = ("arr_Hz_final.npy", "cov_Hz_final.npy")
        products = {
            "standalone": published(*[(cache / item).read_bytes() for item in keys]),
            "zip": published(*map(f.read, keys)),
        }
        rows = []
        for tag, (z, v, m) in products.items():
            for i in range(len(z)):
                rows.append(
                    [tag, z[i], v[i], np.sqrt(m[i, i]), np.linalg.matrix_rank(m)]
                )
        write(out / "stack_products.csv", "product z H sigma rank", rows)
        with f.open("baseline_burnin.txt") as stream:
            chain = np.loadtxt(stream)
    if len(chain) != 238480 or not np.all(np.isfinite(chain)):
        raise ValueError("chain")
    idx = np.searchsorted(GROUPS, a.group)

    def contributions(row):
        h, q, j = row[:, -3:].T[:, :, None]
        ref = row[:, idx + 2]
        model = ref - ALVAREZ_K / h * (
            y - (2 + q) / 2 * y**2 + (1 + q + 0.5 * q**2 - j / 6) * y**3
        )
        resid = (model - a.t) / a.dt
        return -np.log(np.sqrt(2 * np.pi) * a.dt) - 0.5 * resid**2

    # Retrospective diagnosis. One removed term can explain the log-likelihood
    # gap only if it works for the entire chain at the original pivot.
    probe = chain[::211]
    terms = contributions(probe)
    errors = terms.sum(axis=1) - probe[:, 1]
    maxima = np.max(abs(errors[:, None] - terms), axis=0)
    match = int(np.argmin(maxima))
    write(
        out / "stack_omissions.csv",
        "group stack z max_probe_error",
        [[r.group, r.index, r.z, v] for r, v in zip(a, maxima, strict=True)],
    )
    if (a.group[match], a.index[match]) != (320355, 54):
        raise ValueError("unexpected stack")
    err = []
    remaining = []
    for row in np.array_split(chain, 120):
        terms = contributions(row)
        diff = terms.sum(axis=1) - row[:, 1]
        err.extend(diff)
        remaining.extend(diff - terms[:, match])
    parity = max(abs(np.asarray(remaining)))
    print("Single-omission reconstruction", match, parity, flush=True)
    if parity > 1e-7:
        raise ValueError("chain reconstruction")
    cov = np.load(cache / "cov_Hz_final.npy", allow_pickle=False)
    if cov.shape != (45, 45) or not np.allclose(cov, cov.T):
        raise ValueError("covariance")
    ev = np.linalg.eigvalsh(cov)[::-1]
    write(out / "stack_eigenvalues.csv", "index eigenvalue", enumerate(ev, 1))
    shifts = np.array(err)
    write(
        out / "stack_replay.csv",
        "n z0 chain_size printed_H kde_H p16 p50 p84 cov_rank min_eig max_error median_error max_centered_error removed_group removed_stack parity_error",
        [
            [
                len(a),
                z0,
                len(chain),
                95.1,
                mode(chain[:, -3]),
                *np.percentile(chain[:, -3], [16, 50, 84]),
                np.linalg.matrix_rank(cov),
                ev[-1],
                max(abs(shifts)),
                np.median(shifts),
                max(abs(shifts - np.median(shifts))),
                a.group[match],
                a.index[match],
                parity,
            ]
        ],
    )
    print("chain", z0, np.percentile(shifts, [0, 10, 50, 90, 100]), flush=True)


def mode(H):
    grid = np.linspace(85, 105, 401)
    return grid[np.argmax(gaussian_kde(H)(grid))]


def design(a):
    return (a.group[:, None] == np.unique(a.group)).astype(float)


def time_fit(a, k):
    # An unrestricted Taylor fit used only for an empirical differential age.
    z0 = 0.57

    def row(z):
        return np.array([(z - z0) ** j for j in range(1, k + 1)])

    X = np.column_stack([design(a), row(a.z).T])
    Xw = X / a.dt[:, None]
    inv = np.linalg.pinv(Xw)
    pars = inv @ (a.t / a.dt)
    if np.linalg.matrix_rank(Xw) < X.shape[1]:
        return [""] * 6
    diff = row(0.55) - row(0.70)
    H = -K / (1 + z0) / pars[-k]
    return [
        np.linalg.norm(Xw @ pars - a.t / a.dt) ** 2,
        H,
        abs(H / pars[-k]) * np.linalg.norm(inv[-k]),
        diff @ pars[-k:],
        np.linalg.norm(diff @ inv[-k:]),
        sum(a["count"]),
    ]


def windows(a, half=0.025):
    work = []
    for g in np.unique(a.group):
        low = (a.group == g) & (abs(a.z - 0.55) < half)
        high = (a.group == g) & (abs(a.z - 0.70) < half)
        if not low.any() or not high.any():
            continue
        v = 1 / a.dt**2
        u = v * low / sum(v[low])
        w = v * high / sum(v[high])
        work.append([g, sum(low), sum(high), u, w])
    if work:
        r = np.array([np.linalg.norm((u - w) * a.dt) ** -2 for _, _, _, u, w in work])
        r /= sum(r)
        work.append(
            [
                0,
                sum(rec[1] for rec in work),
                sum(rec[2] for rec in work),
                r @ np.stack([rec[3] for rec in work]),
                r @ np.stack([rec[4] for rec in work]),
            ]
        )
    return work


def prediction(r, z):
    nodes = (z[:, None] * T).ravel()
    elapsed = r.model.evaluate(nodes, r.theta)[0] / (1 + nodes)
    return -z * K / r.theta[0] * (elapsed.reshape(len(z), -1) @ W)


def evaluate(a, fits, selection):
    X = design(a)
    record = []
    for key, r in fits.items():
        pred = prediction(r, a.z)
        for drift in ("none", "common", "per_group"):
            Z = (
                X
                if drift == "none"
                else np.column_stack(
                    [X, (a.z - 0.57)[:, None] * (X if drift == "per_group" else 1)]
                )
            )
            J = Z / a.dt[:, None]
            y = (a.t - pred) / a.dt
            est, _, rank, _ = np.linalg.lstsq(J, y, rcond=None)
            if rank != Z.shape[1]:
                raise ValueError("rank-deficient formation model")
            record.append(
                [
                    selection,
                    key,
                    drift,
                    len(y),
                    rank,
                    np.linalg.norm(J @ est - y) ** 2,
                    est[-1] if drift == "common" else "",
                    r.model.elapsed(r.theta, 0.55, 0.70),
                ]
            )
    return record


def main():
    args = options()
    inputs(args)
    study = Study(args)
    fits = {
        r.model.label: r
        for r in results(args.out, "des", study.panel(PANELS["des"]))
        if r.model.label in PROBES
    }
    summary, contrasts, allfits = [], [], []
    for sn in range(150, 49, -10):
        for relation in ["ALVAREZ", "JOHANSSON", "THOMAS"]:
            for cosmology in ["PLANCK", "RIESS"]:
                config = (relation, cosmology, sn)
                sample = load(args.cache, config)
                modes = ["release"]
                if config == BASELINE:
                    trace(sample, args.cache, args.out)
                    replay(sample[cuts(sample)], args.cache, args.out)
                    modes.extend(
                        [
                            "chain_reconstruction",
                            "no_age_cut",
                            "above250",
                            "above280",
                            "below280",
                            "sixth",
                        ]
                    )
                for label in modes:
                    a = sample[cuts(sample, label)]
                    pre = [*config, label]
                    if not len(a):
                        summary.append([*pre, 0, 0, *[""] * 7])
                        continue
                    for degree in (1, 2, 3):
                        summary.append(
                            [
                                *pre,
                                len(a),
                                len(np.unique(a.group)),
                                degree,
                                *time_fit(a, degree),
                            ]
                        )
                    for half in [0.015, 0.025, 0.04] if config == BASELINE else [0.025]:
                        for g, i, j, u, v in windows(a, half):
                            weights = u - v
                            if abs(weights.sum()) > 1e-10:
                                raise ValueError("drifting intercept")
                            dt = weights @ a.t
                            side = [weights @ prediction(r, a.z) for r in fits.values()]
                            contrasts.append(
                                [
                                    *pre,
                                    half,
                                    g,
                                    i,
                                    j,
                                    u @ a.z,
                                    v @ a.z,
                                    dt,
                                    np.linalg.norm(a.dt * weights),
                                    *side,
                                ]
                            )
                    if config == BASELINE:
                        allfits.extend(evaluate(a, fits, label))
                print(*config, len(sample), sum(cuts(sample)), flush=True)
    write(
        args.out / "stack_trends.csv",
        "relation selection sn cut n groups degree chi2 H057 sigma_H dt_Gyr sigma_dt galaxies",
        summary,
    )
    write(
        args.out / "stack_contrasts.csv",
        "relation selection sn cut half_width group n_lo n_hi z_lo z_hi dt_Gyr sigma_dt "
        + " ".join(fits),
        contrasts,
    )
    write(
        args.out / "stack_models.csv",
        "cut model drift n rank chi2 drift_Gyr_per_z exact_dt",
        allfits,
    )


if __name__ == "__main__":
    main()
