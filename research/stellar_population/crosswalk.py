"""Crosswalk the released R22 non-SN fit to Pantheon+ calibrator rows.

Only historical, byte-pinned development inputs are read. The Pantheon+
STATONLY and STAT+SYS matrices are never called a host-distance covariance.
"""

import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal
import hashlib
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
from scipy.linalg import cholesky, qr, solve_triangular


HERE = Path(__file__).resolve().parent
AXES = HERE.parent / "pantheon_axes" / "candidate-order.csv"
TAIL = "_shoes_ceph_topantheonwt6.0_112221.fits"
R22_PINS = {
    "alll" + TAIL: "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8",
    "ally" + TAIL: "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433",
    "allc" + TAIL: "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172",
    "table2.tex": "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4",
}
PP_PINS = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STATONLY.cov": "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    "r22.txt": "cb075a9089294197178ea49385657839a15554b32b497f15e490782c48589c5e",
}
CANDIDATE_PIN = "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8"
ALIASES = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
HOST_ALIASES = {"N0105": "N105A", "N0976": "N976A"}


def checked(path, expected):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != expected:
        raise ValueError(f"different source bytes: {path}")
    return path


def host_alias(name):
    return HOST_ALIASES.get(name, name)


@dataclass
class Fit:
    coefficients: np.ndarray
    covariance: np.ndarray
    lower: np.ndarray
    basis: np.ndarray
    upper: np.ndarray

    def response(self, shift):
        """Fixed-design derivative applied to an observation perturbation."""
        whitened = solve_triangular(self.lower, shift, lower=True, check_finite=False)
        return solve_triangular(self.upper, self.basis.T @ whitened, check_finite=False)


def gls(design, value, covariance):
    lower = cholesky(covariance, lower=True, check_finite=False)
    whitened = solve_triangular(lower, design, lower=True, check_finite=False)
    basis, upper = qr(whitened, mode="economic", check_finite=False)
    rhs = solve_triangular(lower, value, lower=True, check_finite=False)
    coefficients = solve_triangular(upper, basis.T @ rhs, check_finite=False)
    inverse_upper = solve_triangular(upper, np.eye(upper.shape[0]), check_finite=False)
    parameter_covariance = inverse_upper @ inverse_upper.T
    return Fit(coefficients, parameter_covariance, lower, basis, upper)


def table6(text):
    section = text.split("Table 6. Approximations for Distance Parameters", 1)[1]
    section = section.split("Note—", 1)[0]
    lines = [
        line.split()
        for line in section.splitlines()
        if len(line.split()) == 12 and line.split()[0].isdigit()
    ]
    if len(lines) != 42 or [int(row[0]) for row in lines] != list(range(1, 43)):
        raise ValueError("unexpected R22 Table 6 extraction")
    events = {}
    by_host = {}
    for row in lines:
        host, event = host_alias(row[1]), row[2]
        if event in events:
            raise ValueError(f"duplicate R22 event: {event}")
        events[event] = host
        value = (Decimal(row[9]), Decimal(row[10]))
        if host in by_host and by_host[host] != value:
            raise ValueError(f"inconsistent Table 6 distance: {host}")
        by_host[host] = value
    if len(by_host) != 37:
        raise ValueError("unexpected R22 host count")
    return events, by_host


def r22_inputs(directory):
    for name, pin in R22_PINS.items():
        checked(directory / name, pin)
    x = fits.getdata(directory / ("alll" + TAIL))[:46, :3215].T.astype(float)
    y = fits.getdata(directory / ("ally" + TAIL))[:3215].astype(float)
    cov = fits.getdata(directory / ("allc" + TAIL))[:3215, :3215].astype(float)
    if x.shape != (3215, 46) or y.shape != (3215,) or cov.shape != (3215, 3215):
        raise ValueError("unexpected R22 system shape")
    if not np.array_equal(cov, cov.T):
        raise ValueError("asymmetric R22 covariance")
    rows = (directory / "table2.tex").read_text().splitlines()[8:2158]
    stars = [line.split("&")[0].strip() for line in rows]
    hosts = tuple(sorted(set(stars)))
    if len(stars) != 2150 or len(hosts) != 37:
        raise ValueError("unexpected R22 Cepheid catalogue")
    np.testing.assert_array_equal(x[:2150, :37], np.array(stars)[:, None] == hosts)
    np.testing.assert_array_equal(np.flatnonzero(x[:, 42]), np.arange(3130, 3207))
    if (
        int(np.count_nonzero(x[:3130, 37])) != 443
        or int(np.count_nonzero(x[:3130, 40])) != 55
    ):
        raise ValueError("unexpected N4258 or M31 anchor columns")
    keep = np.r_[0:3130, 3207:3215]
    non_sn_x = np.delete(x[keep], 42, axis=1)
    non_sn_cov = cov[np.ix_(keep, keep)]
    fit = gls(non_sn_x, y[keep], non_sn_cov)
    return hosts, fit, non_sn_x, y[keep]


def candidate_order():
    checked(AXES, CANDIDATE_PIN)
    with AXES.open(newline="") as stream:
        reader = csv.reader(stream)
        if next(reader) != ["table_index", "covariance_index"]:
            raise ValueError("unexpected candidate map header")
        pairs = [(int(i), int(j)) for i, j in reader]
    if [i for i, _ in pairs] != list(range(1701)) or sorted(
        j for _, j in pairs
    ) != list(range(1701)):
        raise ValueError("incomplete candidate map")
    return np.array([j for _, j in pairs])


def release_table(directory):
    for name, pin in PP_PINS.items():
        checked(directory / name, pin)
    lines = (directory / "Pantheon+SH0ES.dat").read_text().splitlines()
    columns = lines[0].split()
    if len(set(columns)) != len(columns):
        raise ValueError("duplicate Pantheon+ column")
    rows = [dict(zip(columns, line.split(), strict=True)) for line in lines[1:] if line]
    indices = np.array([i for i, row in enumerate(rows) if row["IS_CALIBRATOR"] == "1"])
    if len(rows) != 1701 or len(indices) != 77:
        raise ValueError("unexpected Pantheon+ selection")
    events, paper = table6((directory / "r22.txt").read_text())
    attached = []
    for i in indices:
        event = ALIASES.get(rows[i]["CID"], rows[i]["CID"])
        if event not in events:
            raise ValueError(f"unknown calibrator event: {event}")
        host = events[event]
        distance = rows[i]["CEPH_DIST"]
        if abs(Decimal(distance) - paper[host][0]) > Decimal("0.002"):
            raise ValueError(f"calibrator distance disagrees with Table 6: {event}")
        attached.append((i, event, host, distance))
    if (
        len(set(event for _, event, _, _ in attached)) != 42
        or len(set(host for _, _, host, _ in attached)) != 37
    ):
        raise ValueError("incomplete R22-to-Pantheon+ event map")
    values = {}
    for _, _, host, value in attached:
        values.setdefault(host, set()).add(value)
    if any(len(v) != 1 for v in values.values()):
        raise ValueError("inconsistent CEPH_DIST within a host")
    q = candidate_order()
    for i in range(len(rows)):
        if rows[i]["zHD"] != rows[q[i]]["zHD"]:
            raise ValueError("candidate moves a row across redshift groups")
    return rows, indices, attached, paper, values, q


def release_covariance(path, indices):
    raw = np.fromfile(path, sep=" ")
    if raw.size != 1 + 1701**2 or raw[0] != 1701 or not np.isfinite(raw).all():
        raise ValueError(f"unexpected Pantheon+ covariance: {path}")
    matrix = raw[1:].reshape(1701, 1701)[np.ix_(indices, indices)]
    return (matrix + matrix.T) / 2


def rounding_interval(value, reference):
    printed = Decimal(value)
    half_step = Decimal(10) ** printed.as_tuple().exponent / 2
    difference = float(printed) - reference
    return (
        difference,
        float(half_step),
        difference - float(half_step),
        difference + float(half_step),
    )


def mean_range(values):
    return float(np.mean(values)), float(np.min(values)), float(np.max(values))


def crosswalk(r22_directory, pp_directory):
    hosts, fit, design, y = r22_inputs(r22_directory)
    rows, indices, attached, paper, values, q = release_table(pp_directory)
    if set(hosts) != set(values):
        raise ValueError("different R22 and Pantheon+ host sets")
    host_position = {host: i for i, host in enumerate(hosts)}
    curve_hosts = np.array([host for _, _, host, _ in attached])
    lift = np.zeros((77, 37))
    lift[np.arange(77), [host_position[h] for h in curve_hosts]] = 1
    if not np.array_equal(lift.sum(axis=1), np.ones(77)):
        raise ValueError("invalid curve-to-host attachment")
    distance_covariance = fit.covariance[:37, :37]
    lifted = lift @ distance_covariance @ lift.T

    host_rows = []
    intervals = []
    for j, host in enumerate(hosts):
        value = next(iter(values[host]))
        difference, half_step, low, high = rounding_interval(value, fit.coefficients[j])
        intervals.append((low, high))
        sigma = float(np.sqrt(distance_covariance[j, j]))
        paper_mu, paper_sigma = paper[host]
        host_rows.append(
            {
                "host": host,
                "curves": int(np.count_nonzero(curve_hosts == host)),
                "events": len(
                    {event for _, event, name, _ in attached if name == host}
                ),
                "ceph_dist_mag": value,
                "r22_non_sn_mu_mag": f"{fit.coefficients[j]:.9f}",
                "ceph_minus_r22_mag": f"{difference:.9f}",
                "ceph_print_half_step_mag": f"{half_step:.9f}",
                "r22_distance_sigma_mag": f"{sigma:.9f}",
                "r22_table6_mu_mag": str(paper_mu),
                "r22_table6_sigma_mag": str(paper_sigma),
            }
        )

    curve_rows = []
    for curve, (i, event, host, value) in enumerate(attached):
        curve_rows.append(
            {
                "table_index": i,
                "covariance_index_positional": i,
                "covariance_index_candidate": int(q[i]),
                "cid": rows[i]["CID"],
                "r22_event": event,
                "host": host,
                "ceph_dist_mag": value,
                "r22_non_sn_mu_mag": f"{fit.coefficients[host_position[host]]:.9f}",
            }
        )

    stat_pos = release_covariance(pp_directory / "Pantheon+SH0ES_STATONLY.cov", indices)
    stat_cand = release_covariance(
        pp_directory / "Pantheon+SH0ES_STATONLY.cov", q[indices]
    )
    total_pos = release_covariance(
        pp_directory / "Pantheon+SH0ES_STAT+SYS.cov", indices
    )
    total_cand = release_covariance(
        pp_directory / "Pantheon+SH0ES_STAT+SYS.cov", q[indices]
    )
    groups = {host: np.flatnonzero(curve_hosts == host) for host in hosts}
    covariance_rows = []
    comparisons = {"positional": [], "candidate": []}
    pair_spread = {"positional": [], "candidate": []}
    for a, first in enumerate(hosts):
        for b in range(a, len(hosts)):
            second = hosts[b]
            record = {
                "host_a": first,
                "host_b": second,
                "r22_distance_cov_mag2": f"{distance_covariance[a, b]:.10f}",
                "curve_pairs": "",
                "statonly_pos_mean_mag2": "",
                "statonly_pos_min_mag2": "",
                "statonly_pos_max_mag2": "",
                "statonly_candidate_mean_mag2": "",
                "statonly_candidate_min_mag2": "",
                "statonly_candidate_max_mag2": "",
            }
            if a != b:
                for label, matrix in (("pos", stat_pos), ("candidate", stat_cand)):
                    block = matrix[np.ix_(groups[first], groups[second])]
                    mean, low, high = mean_range(block)
                    record[f"statonly_{label}_mean_mag2"] = f"{mean:.10f}"
                    record[f"statonly_{label}_min_mag2"] = f"{low:.10f}"
                    record[f"statonly_{label}_max_mag2"] = f"{high:.10f}"
                    full_label = "positional" if label == "pos" else label
                    comparisons[full_label].append(mean - distance_covariance[a, b])
                    pair_spread[full_label].append(high - low)
                record["curve_pairs"] = len(groups[first]) * len(groups[second])
            covariance_rows.append(record)

    def covariance_summary(label, stat, total):
        residual = stat - lifted
        systematic_increment = total - stat
        difference = systematic_increment - lifted
        deviations = np.array(comparisons[label])
        return {
            "crosshost_pair_count": len(deviations),
            "crosshost_mean_difference_mag2": float(deviations.mean()),
            "crosshost_rms_difference_mag2": float(np.sqrt(np.mean(deviations**2))),
            "crosshost_max_abs_difference_mag2": float(np.max(abs(deviations))),
            "max_within_host_pair_spread_mag2": float(max(pair_spread[label])),
            "min_eigen_statonly_minus_r22_lift_mag2": float(
                np.linalg.eigvalsh(residual)[0]
            ),
            "min_eigen_total_minus_statonly_mag2": float(
                np.linalg.eigvalsh(systematic_increment)[0]
            ),
            "negative_diagonals_total_minus_statonly": int(
                np.count_nonzero(np.diag(systematic_increment) < 0)
            ),
            "min_eigen_total_minus_statonly_minus_r22_lift_mag2": float(
                np.linalg.eigvalsh(difference)[0]
            ),
        }

    errors = np.array([float(row["ceph_minus_r22_mag"]) for row in host_rows])
    sigma_errors = [
        abs(float(row["r22_distance_sigma_mag"]) - float(row["r22_table6_sigma_mag"]))
        for row in host_rows
    ]
    summary = {
        "r22_equations": len(y),
        "r22_host_parameters": len(hosts),
        "pantheon_curves": len(attached),
        "pantheon_events": len({event for _, event, _, _ in attached}),
        "pantheon_hosts": len(values),
        "candidate_displaced_table_rows": int(np.count_nonzero(q != np.arange(1701))),
        "candidate_displaced_calibrator_curves": int(
            np.count_nonzero(q[indices] != indices)
        ),
        "ceph_minus_r22_mean_mag": float(errors.mean()),
        "ceph_minus_r22_rms_mag": float(np.sqrt(np.mean(errors**2))),
        "ceph_minus_r22_min_mag": float(errors.min()),
        "ceph_minus_r22_max_mag": float(errors.max()),
        "ceph_minus_r22_max_abs_mag": float(np.max(abs(errors))),
        "ceph_outside_zero_rounding_cell": sum(
            abs(float(row["ceph_minus_r22_mag"]))
            > float(row["ceph_print_half_step_mag"])
            for row in host_rows
        ),
        "r22_table6_sigma_max_abs_difference_mag": float(max(sigma_errors)),
        "common_offset_rounding_gap_mag": float(
            max(low for low, _ in intervals) - min(high for _, high in intervals)
        ),
        "positional": covariance_summary("positional", stat_pos, total_pos),
        "candidate_sensitivity": covariance_summary("candidate", stat_cand, total_cand),
    }
    return summary, host_rows, curve_rows, covariance_rows, fit, design, y


def write_rows(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "r22", type=Path, help="pinned R22 FITS and table2.tex directory"
    )
    parser.add_argument(
        "pantheon", type=Path, help="pinned Pantheon+ files and r22.txt"
    )
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    summary, hosts, curves, covariance, *_ = crosswalk(args.r22, args.pantheon)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, rows in (
        ("crosswalk_hosts.csv", hosts),
        ("crosswalk_curves.csv", curves),
        ("crosswalk_cov.csv", covariance),
    ):
        write_rows(args.out / name, rows)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
