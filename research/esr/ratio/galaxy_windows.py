"""Finite radial paths in the SDSS and DESI galaxy data. Development diagnostics."""

import os
import subprocess
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline

from galaxy_inputs import Sky
from galaxy_overlap import SAMPLES, xyz
from peaks import OM
from releases import HERE, options, write

# isort: split
from observations import C

SEPARATIONS = (25, 50, 80, 120, 130, 150)
COUNTS = {
    "boss1": 604001,
    "boss2": 686370,
    "boss3": 594003,
    "lrg16": 377458,
    "lrg16rec": 377458,
    "qso16": 343708,
    "bgs": 300017,
    "lrg1": 506905,
    "lrg2": 771875,
    "lrg3": 859824,
    "elg1": 1016340,
    "elg2": 1415687,
    "qso": 856652,
    "eq2_elg": 457360,
    "eq2_qso": 154156,
}
WEIGHTS = {
    "wide": (slice(1, 5), slice(None)),
    "radial": (slice(1, 5), slice(4, 5)),
    "peak": (slice(2, 3), slice(4, 5)),
    "transverse": (slice(1, 5), slice(0, 1)),
    "dr16": (slice(0, 4), slice(None)),
}
GRID = 2000


def fid(name):
    return (
        0.31
        if SAMPLES[name][0] in {"BOSS", "combined", "reconstructed", "eQSO"}
        else OM
    )


def expansion(z, omega):
    return np.sqrt(1 + omega * ((1 + np.asarray(z)) ** 3 - 1))


def cells(name):
    _, lo, hi = SAMPLES[name]
    return np.arange(round(lo * GRID), round(hi * GRID) + 1) / GRID


def distance(om):
    z = np.arange(24001) / 1e4
    return CubicSpline(z, (C / 100) / expansion(z, om)).antiderivative()


def compile_counter(directory):
    binary = Path(directory) / "window"
    subprocess.run(
        [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-ffp-contract=off",
            "-o",
            str(binary),
            str(HERE / "galaxy_pairs.cpp"),
        ],
        check=True,
    )
    return binary


def count(binary, data, z, om):
    ra, dec, red, w = data
    s = distance(om)
    d = s(red)
    n = len(z) - 1
    grid = np.ascontiguousarray(s(z), dtype="=f8")
    t = (red - z[0]) * n / (z[-1] - z[0])
    coords = xyz(ra, dec) * d[:, None]
    rows = np.column_stack((coords, red, w, d, t)).astype("=f8", copy=False)
    result = subprocess.run(
        [binary, str(len(red)), str(n)],
        input=grid.tobytes() + rows.tobytes(),
        stdout=subprocess.PIPE,
        check=True,
    )
    counts = np.loadtxt(StringIO(result.stdout.decode())).reshape(5, 5, 5 + 2 * n)
    if np.any(counts[:, :, 5 + n :] < -1e-7):
        raise ValueError("negative path")
    counts[:, :, 5 + n :] = np.maximum(0, counts[:, :, 5 + n :])
    for piece in (counts[:, :, 5 : 5 + n], counts[:, :, 5 + n :]):
        if not np.allclose(piece.sum(axis=2), counts[:, :, 1], rtol=3e-10, atol=1e-7):
            raise ValueError("lost weight")
    return counts


def summarize(name, cap, mode, sel, x):
    lo, hi = sel
    m = x[lo, hi].sum(axis=(0, 1))
    number, weight, wz, wz2, raw = m[:5]
    center, path = m[5:].reshape(2, -1) / weight
    z = cells(name)
    node = 0.5 * (z[1:] + z[:-1])
    p = path @ node
    s = SEPARATIONS
    row = [
        name,
        cap,
        mode,
        s[lo.start or 0],
        s[lo.stop or 5],
        (hi.start or 0) / 5,
        (hi.stop or 5) / 5,
        int(number),
        weight,
        raw / number,
        wz / weight,
        np.sqrt(wz2 / weight - (wz / weight) ** 2),
        p,
        np.sqrt(path @ (node - p) ** 2),
        np.max(np.abs(np.cumsum(center - path))),
    ]
    return row, center, path


def report(a):
    sky = Sky(a)
    with TemporaryDirectory() as d:
        binary = compile_counter(d)
        info, details, hist = [], [], []
        for name, spec in SAMPLES.items():
            grid = cells(name)
            om = fid(name)
            totals = 0
            regions = {}
            for cap, data in zip(("N", "S"), sky.select(*spec), strict=True):
                z, w = data[2:]
                totals += len(z)
                stats = [
                    name,
                    *spec,
                    om,
                    cap,
                    len(z),
                    min(z),
                    max(z),
                    w.sum(),
                    np.mean(z),
                    np.average(z, weights=w),
                    np.min(w),
                    np.max(w),
                ]
                info.append(stats)
                regions[cap] = count(binary, data, grid, om)
            if totals != COUNTS[name]:
                raise ValueError((name, totals))
            regions["both"] = regions["N"] + regions["S"]
            for cap, t in regions.items():
                for mode, sel in WEIGHTS.items():
                    row, center, path = summarize(name, cap, mode, sel, t)
                    details.append(row)
                    if cap == "both":
                        print(name, mode, row[7], row[10], row[12], flush=True)
                        for j, (x, y) in enumerate(zip(center, path, strict=True)):
                            hist.append([name, mode, j, x, y])
    write(
        a.out / "galaxy_counts.csv",
        "sample catalogue min_z_cut max_z_cut fiducial_dust cap N zmin zmax sum_weight mean_z weighted_z min_weight max_weight",
        info,
    )
    write(
        a.out / "galaxy_pairs.csv",
        "sample cap mode min_s max_s min_mu max_mu pairs pair_weight unweighted_midpoint weighted_midpoint midpoint_sd path_mean path_sd ks",
        details,
    )
    write(a.out / "galaxy_windows.csv", "sample mode index center path", hist)


if __name__ == "__main__":
    report(options())
