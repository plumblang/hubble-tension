"""Nested calibration contrasts using the development catalogue and published fields."""

import csv
from dataclasses import dataclass
from decimal import Decimal as D
import hashlib
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cholesky, qr, solve_triangular

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cepheid_response"))
from verify import raw  # noqa: E402

STARS = "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4"
FIELDS = "4d19cff6055352f51e7ecceefc35bc00e0d6cfe90ccbdeabe7205913d88ae2df"
ANCHORS = ("MW", "LMC", "N4258")
RADII = ("0.4", "1.4", "5.1", "18.1", "50.0")
PROXIES = ("potential", "acceleration", "curvature")
TARGET = 11.25 * np.log10(1.032)


def source(path, sha):
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != sha:
        raise ValueError(f"{path.name} differs from its published bytes")
    return payload.decode().splitlines()


def host_identity(lines, design):
    rows = [line.split("&") for line in lines[8:2158]]
    names = np.array([parts[0].strip() for parts in rows])
    printed = [D(parts[4].strip()) for parts in rows]
    labels = sorted(set(names))
    if len(labels) != 37 or len(rows) != 2150:
        raise ValueError("incomplete host catalogue")
    # Field names are in the same sorted order as the first 37 host columns.
    np.testing.assert_array_equal(design[:2150, :37], names[:, None] == labels)
    np.testing.assert_array_equal(design[:2150, 38], 1)
    np.testing.assert_array_equal(
        design[:, :37].sum(axis=1) - design[:, 42], np.arange(len(design)) < 2150
    )
    # Intersect the print-rounding cell with the binary32 log-period cell.
    periods = np.array(printed, dtype=float)
    precision = 0.5 * np.array([10.0 ** p.as_tuple().exponent for p in printed])
    log_period = design[:2150, 41]
    rounded = log_period.astype(np.float32)
    np.testing.assert_array_equal(rounded, log_period)
    low, high = [
        10 ** (1 + (log_period + np.nextafter(rounded, np.float32(end))) / 2)
        for end in (-np.inf, np.inf)
    ]
    if not np.all((low <= periods + precision) & (high >= periods - precision)):
        raise ValueError("inconsistent period or row identity")
    return names


def masks(lines, names):
    hosts = set(names)
    catalogue = {}
    for line in lines[21:]:
        field, *data, radius = line.split()
        key = (field, radius)
        if key in catalogue or len(data) != 9:
            raise ValueError(f"duplicate or invalid field {key}")
        values = tuple(map(D, data))
        for lo, mid, hi in zip(values[::3], values[1::3], values[2::3], strict=True):
            if not lo <= mid <= hi:
                raise ValueError(f"unordered limits {key}")
        catalogue[key] = values
    expected = {(h, r) for h in hosts | set(ANCHORS) | {"SMC", "M31"} for r in RADII}
    if set(catalogue) != expected:
        raise ValueError("unexpected field or radius")
    controls, rows = {}, []
    for j, proxy in enumerate(PROXIES):
        for radius in RADII:
            name = proxy + "_" + radius.replace(".", "_")
            upper = tuple(catalogue[h, radius][3 * j + 2] for h in ANCHORS)
            keep = set()
            for h in sorted(hosts):
                low = catalogue[h, radius][3 * j]
                flag = any(low >= limit for limit in upper)
                if flag:
                    keep.add(h)
                rows.append([name + "_" + h, low, *upper, int(flag)])
            controls[name] = keep
    controls["common"] = set.intersection(*controls.values())
    if not controls["common"]:
        raise ValueError("no forced control host")
    return controls, rows


def minimal_controls(controls):
    rules = {key: val for key, val in controls.items() if key != "common"}
    minimal = {}
    for key, hosts in rules.items():
        if (
            not any(other < hosts for other in rules.values())
            and hosts not in minimal.values()
        ):
            minimal[key] = hosts
    if not minimal or not all(
        any(m <= hosts for m in minimal.values()) for hosts in rules.values()
    ):
        raise ValueError("incomplete coverage")
    return tuple(minimal)


def inputs(path):
    y, x, cov = raw(path)
    names = host_identity(source(path / "table2.tex", STARS), x)
    controls, rows = masks(source(path / "Table_I.txt", FIELDS), names)
    selected = {"calibrator": np.arange(len(y))}
    for key, keep in controls.items():
        selected[key] = np.r_[
            np.flatnonzero(np.isin(names, list(keep))), np.arange(2150, len(y))
        ]
    return y, x, cov, names, controls, rows, selected


@dataclass
class Fit:
    indices: np.ndarray
    weight: np.ndarray
    dual: np.ndarray
    mean: float
    variance: float
    chi2: float


def gls(y, x, cov, indices):
    """Return full-length weights, including exact zeros for omitted equations."""
    if len(np.unique(indices)) != len(indices):
        raise ValueError("duplicate observation")
    lower = cholesky(cov[np.ix_(indices, indices)], lower=True)
    target = np.eye(x.shape[1])[42]
    a = solve_triangular(lower, x[indices], lower=True)
    b = solve_triangular(lower, y[indices], lower=True)
    q, r = qr(a, mode="economic")
    if np.linalg.matrix_rank(r) != len(target):
        raise ValueError("unidentifiable magnitude")
    loading = solve_triangular(r.T, target, lower=True)
    weights = np.zeros(len(y))
    weights[indices] = solve_triangular(lower.T, q @ loading)
    np.testing.assert_allclose(weights @ x, target, atol=2e-12, rtol=0)
    residual = b - q @ (q.T @ b)
    return Fit(
        indices,
        weights,
        solve_triangular(r, loading),
        weights @ y,
        loading @ loading,
        residual @ residual,
    )


def contrast(full, control, cov):
    if not set(control.indices) < set(full.indices):
        raise ValueError("require a strict subset")
    difference = full.weight - control.weight
    variance = control.variance - full.variance
    if not variance > 0:
        raise ValueError("nonpositive variance")
    np.testing.assert_allclose(difference @ cov @ full.weight, 0, atol=2e-14)
    np.testing.assert_allclose(
        difference @ cov @ difference, variance, rtol=2e-10, atol=0
    )
    np.testing.assert_allclose(difference[:2150].sum(), 0, atol=2e-12)
    return full.mean - control.mean, np.sqrt(variance)


def summarize(data, stream):
    y, x, cov, names, controls, _, selections = data
    fits = {key: gls(y, x, cov, keep) for key, keep in selections.items()}
    full = fits["calibrator"]
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        [
            "mask",
            "hosts",
            "stars",
            "difference_mag",
            "sigma_mag",
            "separation",
            "z_uniform",
            "z_screened",
            "control_hosts",
        ]
    )
    for key, hosts in controls.items():
        fit = fits[key]
        d, sigma = contrast(full, fit, cov)
        affected = ~np.isin(names, list(hosts))
        np.testing.assert_array_equal(fit.weight[:2150][affected], 0)
        values = d, sigma, TARGET / sigma, d / sigma, (d - TARGET) / sigma
        writer.writerow(
            [
                key,
                len(hosts),
                len(names) - affected.sum(),
                *(f"{v:.8f}" for v in values),
                " ".join(sorted(hosts)),
            ]
        )
    return fits
