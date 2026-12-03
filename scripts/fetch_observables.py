# TODO(plumb-native): populate `"includes"` on folded covariances (e.g. cc_moresco15_cov.json) so Plumb's double-count guard executes on real flagship data (see plumb-notes/TODO.md E2).
"""Convert the pinned Union3 and BC03 releases. Requires astropy and numpy."""
import argparse
import csv
import hashlib
import json
from bisect import bisect_left
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from astropy.io import fits

from fetch_upstream import fetch


UNION = "https://raw.githubusercontent.com/rubind/union3_release/f5c387349b68f3535fdabf0fbc4f45cd407f9084/"
CC = "https://gitlab.com/mmoresco/CCcovariance/-/raw/881413330a7f1e1e5203607d6964db49b4c6c461/data/"
SOURCES = [
    (UNION, "mu_mat_union3_cosmo=2_mu.fits", "ef98b7dde1025ee7134f3242aaea3f1f0ed3f2b29a718458c550a8e4e24d0349"),
    (CC, "HzTable_MM_BC03.dat", "32ce92caf251cb60a7a837c71f1856bea2b44fa5c1041f85410d11cb8164da98"),
    (CC, "data_MM20.dat", "577ac2f346e346fe7cf94daa7b7000c05d04ebc8a029cda31e0d8643b956a485"),
]


def write(directory, name, schema, **fields):
    doc = dict(schema_version=f"plumb.{schema}/v1", id=name, **fields)
    data = (json.dumps(doc, indent=2) + "\n").encode()
    (directory / (name + ".json")).write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(digest, name)
    return digest


def block(directory, name, role, unit, redshifts, means, covariances, **responses):
    labels = [f"{name}_{i:02}" for i in range(1, len(means) + 1)]
    axes = [dict(id=k, role=role, unit=unit, coordinate=f"z={z}")
            for k, z in zip(labels, redshifts, strict=True)]
    axis_hash = write(directory, name + "_axes", "axis_manifest", items=axes)
    columns = dict(value=means, **responses)
    rows = [dict(label=k, values={c: str(v[i]) for c, v in columns.items()})
            for i, k in enumerate(labels)]
    write(directory, name + "_means", "table", axis_manifest_sha256=axis_hash,
          columns=list(columns), rows=rows)
    for suffix, cov in covariances.items():
        np.linalg.cholesky(np.asarray(cov, dtype=float))
        write(directory, name + "_" + suffix, "matrix", axis_manifest_sha256=axis_hash,
              labels=labels, includes=[], entries=[[str(x) for x in row] for row in cov])


def inverse_spd(matrix):
    """Gauss-Jordan over exact rationals. Positive Schur pivots certify SPD."""
    n = len(matrix)
    rows = [list(row) + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = rows[j][j]
        if pivot <= 0:
            raise ValueError("non-positive precision pivot")
        rows[j] = [x / pivot for x in rows[j]]
        for i, row in enumerate(rows):
            if i != j:
                rows[i] = [a - row[j] * b for a, b in zip(row, rows[j])]
    return [row[n:] for row in rows]


def union3(raw, dest):
    image = fits.getdata(raw / SOURCES[0][1])
    if image.shape != (23, 23):
        raise ValueError("unexpected FITS axes")
    precision = np.vectorize(lambda x: Fraction(float(x)), otypes=[object])(image[1:, 1:])
    asym = abs(precision - precision.T).max()
    if asym > Fraction("1e-10"):
        raise ValueError("precision asymmetry exceeds release tolerance")
    sym = (precision + precision.T) / 2
    covariance = inverse_spd(sym)
    if not np.array_equal(sym @ covariance, np.eye(22)):
        raise ValueError("exact inverse verification failed")
    print(f"maximum precision asymmetry {float(asym):.12g}")
    block(dest, "union3", "sn.union3_modulus", "mag",
          [format(Decimal.from_float(float(x)), "f") for x in image[0, 1:]],
          [Decimal.from_float(float(x)) for x in image[1:, 0]], {"cov": covariance})


def interpolate(grid, z, col):
    i = bisect_left([r[0] for r in grid], z)
    if i == 0 or i == len(grid):
        return grid[0 if i == 0 else -1][col]
    a, b = grid[i-1:i+1]
    return a[col] + (z-a[0]) * (b[col]-a[col]) / (b[0]-a[0])


def chronometers(raw, dest):
    with (raw / SOURCES[1][1]).open() as src:
        rows = list(csv.reader(line for line in src if not line.startswith("#")))
    grid = [[Fraction(s) for s in line.split()]
            for line in (raw / SOURCES[2][1]).read_text().splitlines()
            if line.strip() and not line.startswith("#")]
    z = [r[0] for r in rows]
    h = [Fraction(r[1]) for r in rows]
    diag = np.diag([Fraction(r[2])**2 for r in rows])
    imf, sps = ([v * interpolate(grid, Fraction(zi), j) / 100
                 for zi, v in zip(z, h)] for j in (1, 4))
    cov = diag + np.outer(imf, imf) + np.outer(sps, sps)
    checks = [float(cov[0, 0])**0.5, float(cov[-1, -1])**0.5, float(cov[0, -1])]
    if len(z) != 15 or [round(v, 5) for v in checks] != [5.56595, 49.77309, 17.78472]:
        raise ValueError(f"BC03 extraction mismatch: {checks}")
    print("BC03 reference entries", *checks)
    block(dest, "cc_moresco15", "cc.bc03_rate", "km/s/Mpc", z, h,
          {"cov": cov, "diag_cov": diag}, imf=imf, sps=sps)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="reuse hash-verified downloads")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    args = parser.parse_args()
    with TemporaryDirectory() as temporary:
        cache = args.cache or Path(temporary)
        cache.mkdir(exist_ok=True, parents=True)
        for base, name, pin in SOURCES:
            fetch(cache, base, name, pin)
            print(pin, name)
        args.output.mkdir(exist_ok=True, parents=True)
        union3(cache, args.output)
        chronometers(cache, args.output)
