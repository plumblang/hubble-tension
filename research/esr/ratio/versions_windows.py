"""Membership changes between DR1 clustering catalogues and the resulting pair windows."""

from tempfile import TemporaryDirectory

import numpy as np
from astropy.io import fits

from cluster_fit import table
from galaxy_inputs import DESI, PINS, read
from galaxy_overlap import SAMPLES
from galaxy_windows import WEIGHTS, cells, compile_counter, count, fid, summarize
from releases import need, options, write
from versions_inputs import FILES, LSS, TRACERS, local


def objects(path, spec):
    code, lo, hi = spec
    data = read(path, code)
    mask = (data[2] >= lo) & (data[2] < hi)
    with fits.open(path) as f:
        ids = f[1].data["TARGETID"][mask].astype(np.int64)
    if len(ids) != len(np.unique(ids)) or not np.isfinite(data[:, mask]).all():
        raise ValueError("membership")
    return ids, data[:, mask]


def run(a):
    previous = {
        (r["sample"], r["mode"]): r
        for r in table(a.out / "galaxy_pairs.csv")
        if r["cap"] == "both"
    }
    with TemporaryDirectory() as d:
        binary = compile_counter(d)
        details, stats, hist = [], [], []
        for name in TRACERS:
            spec = SAMPLES[name]
            sums = []
            for cap in ("NGC", "SGC"):
                filename = spec[0] + "_" + cap + "_clustering.dat.fits"
                i, u = objects(need(a, DESI, filename, PINS[filename]), spec)
                j, v = objects(
                    need(local(a, "LSScats_v1.5"), LSS, filename, FILES[filename]), spec
                )
                ids, x, y = np.intersect1d(
                    i, j, assume_unique=True, return_indices=True
                )
                dw = np.log(v[3, y] / u[3, x])
                dz = v[2, y] - u[2, x]
                details.append(
                    [
                        name,
                        cap,
                        len(i),
                        len(j),
                        len(ids),
                        len(i) - len(ids),
                        len(j) - len(ids),
                        np.count_nonzero(dz),
                        np.max(abs(dz)),
                        np.median(abs(dw)),
                        np.quantile(abs(dw), 0.95),
                        np.max(abs(dw)),
                    ]
                )
                sums.append(count(binary, v, cells(name), fid(name)))
            for mode, sel in WEIGHTS.items():
                row, center, path = summarize(name, "both", mode, sel, sum(sums))
                old = previous[name, mode]
                stats.append(
                    [
                        name,
                        mode,
                        row[7],
                        row[10],
                        row[12],
                        row[7] - int(old["pairs"]),
                        row[10] - float(old["weighted_midpoint"]),
                        row[12] - float(old["path_mean"]),
                    ]
                )
                for j, (x, y) in enumerate(zip(center, path, strict=True)):
                    hist.append([name, mode, j, x, y])
            print(name, stats[-4], flush=True)
    write(
        a.out / "versions_membership.csv",
        "sample cap initial later overlap lost added different_z max_abs_dz median_abs_dlogw p95_abs_dlogw max_abs_dlogw",
        details,
    )
    write(
        a.out / "versions_samples.csv",
        "sample mode pairs mid path delta_pairs delta_mid delta_path",
        stats,
    )
    write(a.out / "versions_windows.csv", "sample mode index center path", hist)


if __name__ == "__main__":
    run(options())
