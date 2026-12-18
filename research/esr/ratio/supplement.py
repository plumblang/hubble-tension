"""Check whether the plotted, tabulated and scored unified-tracer distances agree."""

import csv
import io
import zipfile

import numpy as np

from direct import P95, Pair, limits
from releases import (
    DH,
    DM,
    LOW,
    SUPPLEMENT,
    Library,
    join,
    need,
    options,
    pick,
    two,
    unified,
    write,
)

LABELS = {
    "rebin": ("leq1", "leq2", "eq1", "eq2", "qso1"),
    "default": ("leq", "eq", "qso1"),
}
GL, WEIGHTS = np.polynomial.legendre.leggauss(16)


def load(files, group, which, index):
    tag = "rebinned" if group == "rebin" else group
    f = f"chains/{which}/{tag}_combined-tracer"
    if which == "base_w_wa":
        f += "_DESY5-Dovekie_CMB-SPA"
    cfg = files.read(f + "/chain.updated.yaml").decode()
    fields = ["num_massive_neutrinos: 1", "value: 0.06", "value: 3.044", "rs_fid: 1"]
    if not all(name in cfg for name in fields):
        raise ValueError("changed archive background or ruler")
    with files.open(f + f"/chain.{index}.txt") as src:
        cols = src.readline().decode().removeprefix("#").split()
        names = [k.split(".")[-1] for k in cols]
        keep = [
            j
            for j, k in enumerate(names)
            if k
            in {
                "omegam",
                "omegal",
                "H0rdrag",
                "H0",
                "ombh2",
                "omch2",
                "w",
                "wa",
                "chi2__BAO",
            }
            or k.startswith("desi_bao_")
        ]
        mat = np.loadtxt(src, usecols=keep)
    if not np.isfinite(mat).all() or len({names[j] for j in keep}) != len(keep):
        raise ValueError("bad columns")
    ds = dict(zip([names[j] for j in keep], mat.T, strict=True))
    terms = [k for k in ds if k.startswith("desi_bao_")]
    total = np.sum([ds[k] for k in terms], axis=0)
    gap = np.max(abs(total - ds["chi2__BAO"]))
    if len(terms) != 4 + len(LABELS[group]) or gap > 0.00001:
        raise ValueError(("different likelihood decomposition", terms, gap))
    return ds, gap


def coordinates(ds, z, thermal=True):
    # Reconstruct points at which the authors evaluated their likelihood.
    # rdrag and the early sector are labels in this audit only.
    u = np.log1p(np.r_[z * (GL + 1) * 0.5, z])
    om = ds["omegam"][:, None]
    ol = ds["omegal"][:, None]
    w = ds.get("w", -np.ones(len(om)))[:, None]
    wa = ds.get("wa", np.zeros(len(om)))[:, None]
    h2 = (
        om * np.exp(3 * u)
        + (1 - om - ol) * np.exp(4 * u)
        + ol * np.exp(3 * ((1 + w + wa) * u - wa * (1 - np.exp(-u))))
    )
    if thermal:
        # Leading nonrelativistic energy correction for a 0.06 eV relic,
        # <p^2>/(2m^2) today ≈ 6.47*(0.000168/0.06)^2.
        nu = om - (ds["ombh2"] + ds["omch2"])[:, None] / (ds["H0"][:, None] * 0.01) ** 2
        h2 += nu * np.exp(3 * u) * 0.000051 * np.expm1(2 * u)
    D = 299792.458 / (ds["H0rdrag"][:, None] * np.sqrt(h2))
    return np.column_stack(((D[:, :-1] @ WEIGHTS) * z / 2, D[:, -1]))


def values(b):
    s, t = np.sqrt(np.diag(b.cov))
    return [*b.y, s, t, b.cov[0, 1] / (s * t)]


def score(b, X):
    return np.sum(((X - b.y) @ b.W.T) ** 2, axis=1)


def reconstruct(b, X, cost):
    # Recover c + l'v + v'Kv in standardised coordinates and test
    # whether the fitted minimum is consistent with zero.
    sig = np.sqrt(np.diag(b.cov))
    u, v = ((X - b.y) / sig).T
    design = np.column_stack([np.ones(len(u)), u, v, u * u, 2 * u * v, v * v])
    p, _, rank, d = np.linalg.lstsq(design, cost, rcond=None)
    if rank != 6:
        raise ValueError("quadratic not identified")
    precision = np.array([[p[3], p[4]], [p[4], p[5]]])
    np.linalg.cholesky(precision)
    cov = np.linalg.inv(precision)
    shift = -0.5 * cov @ p[1:3]
    mu = b.y + sig * shift
    std = np.sqrt(np.diag(cov))
    out = two(b.z[0], *mu, *(std * sig), cov[0, 1] / np.prod(std))
    return out, p[0] + 0.5 * p[1:3] @ shift, d[0] / d[-1]


def fig6(files, group):
    with files.open(f"plotdata/fig6/{group}_full_compilation.csv") as src:
        rows = list(csv.DictReader(io.TextIOWrapper(src)))
    for tag in ("DM", "DH"):
        pts = [
            (
                float(r["z"]),
                float(r["alpha"]) * float(r["D_fid"]),
                float(r["alpha_err"]) * float(r["D_fid"]),
            )
            for r in rows
            if r["type"] == tag + "_over_rs"
        ]
        yield dict(zip(LABELS[group], pts, strict=True))


def tables(args):
    d = Library(args.std).block("desi_dr2_bao")
    u = unified(args)
    ref = {
        name: pick(d, (z, DM), (z, DH))
        for name, z in [("lrg_z0", 0.510), ("lrg_z1", LOW), ("lya", 2.33)]
    }
    out = {}
    for group, labels in LABELS.items():
        block = u["narrow" if group == "rebin" else "unified"]
        pts = {
            name: pick(block, (z, DM), (z, DH))
            for name, z in zip(labels, np.unique(block.z), strict=True)
        }
        out[group] = ref | pts
    return out


def rms(y):
    return np.sqrt(np.mean(y * y))


def run(args):
    refs = tables(args)
    inferred, diagnostics, comparisons = {}, [], []
    with (
        zipfile.ZipFile(need(args, *SUPPLEMENT)) as root,
        zipfile.ZipFile(io.BytesIO(root.read("plotdata/fig7/chains.zip"))) as files,
    ):
        for group, blocks in refs.items():
            d, h = fig6(root, group)
            for which in ["base_w_wa", "base"]:
                for j in range(1, 5):
                    ds, gap = load(files, group, which, j)
                    for k, b in blocks.items():
                        X = coordinates(ds, b.z[0])
                        cost = ds["desi_bao_" + k]
                        rec, minimum, cond = reconstruct(b, X, cost)
                        if which == "base_w_wa" and j == 1:
                            inferred[group, k] = rec
                            fig = [*d[k], *h[k]] if k in d else [""] * 6
                            comparisons.append(
                                [group, k, b.z[0], *values(b), *values(rec), *fig]
                            )
                        recovered = inferred[group, k]
                        err = score(recovered, X) - cost
                        cold = score(recovered, coordinates(ds, b.z[0], False)) - cost
                        diagnostics.append(
                            [
                                group,
                                k,
                                which,
                                j,
                                len(X),
                                gap,
                                cond,
                                minimum,
                                rms(score(b, X) - cost),
                                rms(err),
                                np.max(abs(err)),
                                rms(cold),
                                *values(rec),
                            ]
                        )
    write(
        args.out / "chain_inputs.csv",
        "group tracer z DM DH sM sH rho inferred_DM inferred_DH inferred_sM inferred_sH inferred_rho fig_zM fig_DM fig_sM fig_zH fig_DH fig_sH",
        comparisons,
    )
    write(
        args.out / "chain_check.csv",
        "group tracer family chain rows sum_gap condition minimum nominal_rms recovered_rms recovered_max cold_rms DM DH sM sH rho",
        diagnostics,
    )
    rows = []
    for source in ["reported", "recovered", "plot"]:
        b = refs["rebin"]["lrg_z1"]
        lrg, sl = b.y[1], np.sqrt(b.cov[1, 1])
        if source == "plot":
            row = next(x for x in comparisons if x[:2] == ["rebin", "eq2"])
            z, y, s = row[-3:]
        else:
            q = (
                refs["rebin"]["eq2"]
                if source == "reported"
                else inferred["rebin", "eq2"]
            )
            z, y, s = q.z[1], q.y[1], np.sqrt(q.cov[1, 1])
        pair = Pair(
            source,
            (LOW, z),
            np.array([y, lrg]),
            np.diag([s * s, sl * sl]),
            "separate likelihoods",
        )
        rows.append(
            [
                source,
                LOW,
                z,
                y,
                s,
                pair.value,
                *pair.bounds(1),
                *pair.bounds(P95),
                *(pair.bounds(P95) * limits(pair.z)),
            ]
        )
    write(
        args.out / "chain_ratio.csv",
        "input low high DH_H sH R lo1 hi1 lo95 hi95 target_low target_high",
        rows,
    )
    for row in rows:
        print(*row)


def recovered(out):
    with (out / "chain_inputs.csv").open() as f:
        rows = {r["tracer"]: r for r in csv.DictReader(f) if r["group"] == "rebin"}
    return join(
        *[
            two(
                *[
                    float(rows[k][field])
                    for field in (
                        "z",
                        "inferred_DM",
                        "inferred_DH",
                        "inferred_sM",
                        "inferred_sH",
                        "inferred_rho",
                    )
                ]
            )
            for k in LABELS["rebin"]
        ]
    )


if __name__ == "__main__":
    run(options())
