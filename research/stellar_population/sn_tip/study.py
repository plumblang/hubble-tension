"""Distance-free Pantheon+ calibrator versus apparent F115W tip contrast.

This is a fixed-selection sensitivity study on already used observations. The
R22 subtraction below is an explicit covariance hypothesis, not a released
Pantheon+ decomposition.
"""

import argparse
import csv
from dataclasses import dataclass
import hashlib
from pathlib import Path

import numpy as np
from scipy.special import ndtr, ndtri


HERE = Path(__file__).resolve().parent
STELLAR = HERE.parents[1] / "stellar_reductions"
SCREEN = HERE.parents[1] / "pantheon_screening"
POPULATION = HERE.parent

PINS = {
    "tracks": "0ab2c4c4aaef2351c2a2e571e0c753f29b63106dab4a58dd3b3e11d2f5cc277d",
    "field": "4d19cff6055352f51e7ecceefc35bc00e0d6cfe90ccbdeabe7205913d88ae2df",
    "tips": "928841f293b9147671157c36ce258e82154ee8c519c18b91515fb672d13d7380",
    "pairs": "c1c106c7d5988dde365fbc0f81b2c61f009e686a6cf0673f959661e22b4faf57",
    "calibration_points": "5e6dfdb3895fef4b00c4187802c4a087b0928b1dbe9b924eefc3ed8d7f227a2a",
    "events": "7f13e307a77262c32bd9fcbb8792f227e706cce15e75763d8cdea498f363bb00",
    "injection": "43c1212af265a7e0894269821f81b9457648ba6966b21daaba577f2241bbb8d6",
    "curves": "3b2ae296d2e31e9850e689bb1afdc2d89d78a3705006156f9b799eacafbbc6c6",
    "distance_cov": "3ce381bc305b91d4aa3c628f99e92054bb1713de219e6e3e50697ad3e0bc05fa",
    "pantheon": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "statonly": "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f",
}
HOSTS = (
    "M101",
    "N1365",
    "N2442",
    "N3972",
    "N4038",
    "N4424",
    "N4536",
    "N4639",
    "N5643",
    "N7250",
)
RESPONDERS = frozenset(("N2442", "N4038", "N5643", "N7250"))
X = 0.012061102659916747
TIP_TRUE_MINUS_INFERRED = -0.0056333710
EVENT_ALIASES = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
HOST_ALIASES = {"N0105": "N105A", "N0976": "N976A"}


def checked(path, pin):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != PINS[pin]:
        raise ValueError(f"different source bytes: {path}")
    return path


def csv_rows(path, pin):
    with checked(path, pin).open(newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or len(reader.fieldnames) != len(
            set(reader.fieldnames)
        ):
            raise ValueError(f"missing or repeated CSV column: {path}")
        return list(reader)


def pantheon_rows(path):
    lines = checked(path, "pantheon").read_text().splitlines()
    columns = lines[0].split()
    if len(columns) != len(set(columns)):
        raise ValueError("repeated Pantheon+ column")
    rows = [dict(zip(columns, line.split(), strict=True)) for line in lines[1:]]
    calibrators = [i for i, row in enumerate(rows) if row["IS_CALIBRATOR"] == "1"]
    if len(rows) != 1701 or len(calibrators) != 77:
        raise ValueError("unexpected Pantheon+ row count")
    return rows, calibrators


@dataclass
class Observations:
    tips: list[dict]
    curves: list[dict]
    apparent_sn: np.ndarray
    apparent_tip: np.ndarray
    colours: np.ndarray
    filters: np.ndarray
    plotted_filters: np.ndarray
    tip_sigma: np.ndarray
    response: np.ndarray
    attachment: np.ndarray
    event_mean: np.ndarray

    @property
    def design(self):
        # Null both the applied and Figure 8 plotted filter assignments.
        # A refitted beta*(c + delta*q) remains in this column span.
        return np.column_stack(
            (
                np.ones(10),
                self.colours,
                self.filters,
                self.plotted_filters,
                self.response,
            )
        )


def observations(pp):
    tips = csv_rows(STELLAR / "tip_fields.csv", "tips")
    pairs = csv_rows(STELLAR / "pairs.csv", "pairs")
    calibration = csv_rows(STELLAR / "calibration_points.csv", "calibration_points")
    if tuple(row["field"] for row in tips[:10]) != HOSTS or len(tips) != 13:
        raise ValueError("changed JWST field set")
    if tuple(row["host"] for row in pairs) != HOSTS:
        raise ValueError("changed already-paired ten hosts")
    if (
        tuple(row["field"] for row in calibration[:10]) != HOSTS
        or len(calibration) != 13
    ):
        raise ValueError("changed Figure 8 input fields")
    if any(
        row["LW"] != tip["LW"]
        for row, tip in zip(calibration[:10], tips[:10], strict=True)
    ):
        raise ValueError("inconsistent tip filter labels")
    injection = csv_rows(POPULATION / "injection_hosts.csv", "injection")
    active = {
        row["host"]
        for row in injection
        if row["host"] in HOSTS and row["active"] == "1"
    }
    if active != RESPONDERS:
        raise ValueError("changed four-host mask")
    events = csv_rows(SCREEN / "hosts.csv", "events")
    event_to_host = {
        row["event"]: HOST_ALIASES.get(row["host"], row["host"]) for row in events
    }
    if len(events) != len(event_to_host) or len(events) != 42:
        raise ValueError("changed R22 event set")
    curves = csv_rows(POPULATION / "crosswalk_curves.csv", "curves")
    table, calibrators = pantheon_rows(pp / "Pantheon+SH0ES.dat")
    if len(curves) != 77 or {int(row["table_index"]) for row in curves} != set(
        calibrators
    ):
        raise ValueError("incomplete Pantheon+ calibrator crosswalk")
    for curve in curves:
        i = int(curve["table_index"])
        event = EVENT_ALIASES.get(table[i]["CID"], table[i]["CID"])
        if (
            curve["cid"] != table[i]["CID"]
            or curve["r22_event"] != event
            or curve["host"] != event_to_host[event]
            or abs(float(curve["ceph_dist_mag"]) - float(table[i]["CEPH_DIST"])) > 1e-9
        ):
            raise ValueError("inconsistent calibrator event attachment")
    curves = [row for row in curves if row["host"] in HOSTS]
    if len(curves) != 19:
        raise ValueError("changed ten-host calibrator curves")

    attachment = np.zeros((len(curves), len(HOSTS)))
    event_mean = np.zeros((len(HOSTS), len(curves)))
    for j, curve in enumerate(curves):
        attachment[j, HOSTS.index(curve["host"])] = 1
    for i, host in enumerate(HOSTS):
        by_event = {}
        for j, curve in enumerate(curves):
            if curve["host"] == host:
                by_event.setdefault(curve["r22_event"], []).append(j)
        if len(by_event) != (2 if host == "N5643" else 1):
            raise ValueError("changed supernova multiplicity")
        if set(by_event) != set(pairs[i]["sn"].split("+")):
            raise ValueError("changed paired supernova identity")
        for members in by_event.values():
            event_mean[i, members] = 1 / (len(by_event) * len(members))
    np.testing.assert_allclose(event_mean @ attachment, np.eye(10), atol=1e-15, rtol=0)
    return Observations(
        tips=tips[:10],
        curves=curves,
        apparent_sn=np.array(
            [float(table[int(row["table_index"])]["m_b_corr"]) for row in curves]
        ),
        apparent_tip=np.array([float(row["m115"]) for row in tips[:10]]),
        colours=np.array([float(row["colour"]) for row in tips[:10]]),
        filters=np.array([float(row["LW"] == "F444W") for row in tips[:10]]),
        plotted_filters=np.array(
            [float(row["plotted_LW"] == "F444W") for row in calibration[:10]]
        ),
        tip_sigma=np.array([float(row["s_tip"]) for row in tips[:10]]),
        response=np.array([float(host in RESPONDERS) for host in HOSTS]),
        attachment=attachment,
        event_mean=event_mean,
    )


def minimum_variance(covariance, design, target=None):
    """Linear contrast with the requested exact nuisance moments."""
    if target is None:
        target = np.zeros(design.shape[1])
        target[-1] = 1.0
    inverse_design = np.linalg.solve(covariance, design)
    weights = inverse_design @ np.linalg.solve(design.T @ inverse_design, target)
    np.testing.assert_allclose(weights @ design, target, atol=1e-11, rtol=0)
    return weights


def tip_response():
    def bracket(x):
        return 1 - 0.04663 * (1 + x) ** 8.389

    value = 2.5 * np.log10(bracket(X) / bracket(0))
    if abs(value - TIP_TRUE_MINUS_INFERRED) > 5e-10:
        raise ValueError("normalized tip response changed")
    return value


def distance_covariance():
    rows = csv_rows(POPULATION / "crosswalk_cov.csv", "distance_cov")
    lookup = {}
    for row in rows:
        key = tuple(sorted((row["host_a"], row["host_b"])))
        if key in lookup:
            raise ValueError("repeated R22 host covariance entry")
        lookup[key] = float(row["r22_distance_cov_mag2"])
    if len(lookup) != 703:
        raise ValueError("incomplete R22 host covariance")
    return np.array([[lookup[tuple(sorted((a, b)))] for b in HOSTS] for a in HOSTS])


def statonly_block(pp, curves, assignment):
    path = checked(pp / "Pantheon+SH0ES_STATONLY.cov", "statonly")
    raw = np.fromfile(path, sep=" ")
    if raw.size != 1 + 1701**2 or raw[0] != 1701:
        raise ValueError("unexpected Pantheon+ matrix size")
    indices = [int(row[f"covariance_index_{assignment}"]) for row in curves]
    if len(set(indices)) != len(indices):
        raise ValueError("reused Pantheon+ covariance axis")
    block = raw[1:].reshape(1701, 1701)[np.ix_(indices, indices)]
    return (block + block.T) / 2


def conditional_noise(obs, pp, assignment):
    block = statonly_block(pp, obs.curves, assignment)
    # Hypothesis only: Pantheon+ STATONLY = SN-only + A*C22*A.T,
    # with zero SN/tip and host-distance/tip cross covariance.
    sn_only = block - obs.attachment @ distance_covariance() @ obs.attachment.T
    np.linalg.cholesky(sn_only)
    tip = obs.attachment @ np.diag(obs.tip_sigma**2) @ obs.attachment.T
    total = sn_only + tip
    if np.linalg.eigvalsh(total).min() <= 0:
        raise ValueError("conditional curve covariance is not positive definite")
    return total, block + tip


def power(signal, sigma):
    return float(ndtr(abs(signal) / sigma - ndtri(0.95)))


def sensitivities(obs, weights):
    tip_covariance = np.diag(obs.tip_sigma**2)
    separate_slopes = np.column_stack(
        (obs.design[:, :-1], obs.colours * obs.filters, obs.response)
    )
    slope_weights = minimum_variance(tip_covariance, separate_slopes)
    n4038 = np.array([float(host == "N4038") for host in HOSTS])
    host_design = np.column_stack((obs.design, n4038))
    host_weights = minimum_variance(
        tip_covariance, host_design, np.array([0.0, 0.0, 0.0, 0.0, 1.0, 0.0])
    )
    apparent = obs.event_mean @ obs.apparent_sn - obs.apparent_tip
    event_alternatives = {}
    for event in ("2013aa", "2017cbv"):
        alternate = obs.event_mean.copy()
        i = HOSTS.index("N5643")
        members = [
            j for j, curve in enumerate(obs.curves) if curve["r22_event"] == event
        ]
        if len(members) != 2:
            raise ValueError("unexpected N5643 supernova curves")
        alternate[i] = 0
        alternate[i, members] = 1 / len(members)
        event_alternatives[event] = float(
            weights @ (alternate @ obs.apparent_sn - obs.apparent_tip)
        )
    return {
        "separate_filter_slopes_tip_sigma": float(
            np.sqrt(slope_weights @ tip_covariance @ slope_weights)
        ),
        "free_N4038_offset_tip_sigma": float(
            np.sqrt(host_weights @ tip_covariance @ host_weights)
        ),
        "free_N4038_offset_observed": float(host_weights @ apparent),
        "N5643_2013aa_only_observed": event_alternatives["2013aa"],
        "N5643_2017cbv_only_observed": event_alternatives["2017cbv"],
    }


def field_masks(r22, weights, response):
    path = checked(r22 / "Table_I.txt", "field")
    field = {}
    cutoff = -8.31085
    for line in path.read_text().splitlines()[21:]:
        name, *values, radius = line.split()
        if radius == "0.4":
            lower, centre, upper = map(float, values[:3])
            if name in field or not lower <= centre <= upper:
                raise ValueError("invalid potential interval")
            field[name] = (lower, centre, upper)
    changing = {host for host, (lo, _, hi) in field.items() if lo < cutoff <= hi}
    if len(field) != 42 or changing != {
        "M31",
        "M101",
        "M1337",
        "N1448",
        "N4038",
        "N4680",
    }:
        raise ValueError("different field box")
    if {h for h in HOSTS if field[h][1] < cutoff} != RESPONDERS:
        raise ValueError("different central assignment")
    out = {}
    for toggle in ((), ("N4038",), ("M101",), ("N4038", "M101")):
        mask = RESPONDERS.symmetric_difference(toggle)
        a = np.array([h in mask for h in HOSTS])
        out["toggle_" + ("_".join(toggle) or "none")] = response * (weights @ a)
    return out


def calibrated_change(delta_115, delta_long, beta):
    return delta_115 - beta * (delta_115 - delta_long)


def transfer_sensitivities(weights):
    tracks = csv_rows(STELLAR / "tip_models.csv", "tracks")
    x0, x1 = (float(row["x_plot"]) for row in tracks[:2])
    luminosity0, luminosity1 = (float(row["L_ratio"]) for row in tracks[:2])
    if not (x0 < X < x1 and 0 < luminosity1 < luminosity0):
        raise ValueError("invalid bracket for the tip response")
    ratio = luminosity1 / luminosity0
    f = (X - x0) / (x1 - x0)
    response = tip_response()
    beta = -0.863
    return {
        "luminosity_chord": 2.5 * np.log10((1 - f) + f * ratio),
        "monotone_lower": 2.5 * np.log10(ratio),
        "monotone_upper": 0.0,
        "long_band_null": response * (1 - beta) / beta,
        "N7250_only_dimming": -response / weights[HOSTS.index("N7250")],
    }


def results(pp):
    obs = observations(pp)
    response = tip_response()
    weights = minimum_variance(np.diag(obs.tip_sigma**2), obs.design)
    curve_weights = obs.event_mean.T @ weights
    apparent = obs.event_mean @ obs.apparent_sn - obs.apparent_tip
    statistic = float(weights @ apparent)
    tip_floor = float(np.sqrt(np.sum((weights * obs.tip_sigma) ** 2)))
    requirement = abs(response) / (ndtri(0.95) + ndtri(0.90))
    conditional = {}
    for assignment in ("positional", "candidate"):
        cov, composite = conditional_noise(obs, pp, assignment)
        optimal = minimum_variance(cov, obs.attachment @ obs.design)
        conditional[assignment] = {
            "fixed_sigma": float(np.sqrt(curve_weights @ cov @ curve_weights)),
            "optimal_sigma": float(np.sqrt(optimal @ cov @ optimal)),
            "composite_sigma": float(
                np.sqrt(curve_weights @ composite @ curve_weights)
            ),
        }
    return obs, weights, statistic, response, tip_floor, requirement, conditional


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pp", type=Path, help="pinned pantheon-response directory")
    parser.add_argument(
        "--r22",
        type=Path,
        help="directory with the pinned field table for the mask checks",
    )
    args = parser.parse_args()
    obs, weights, statistic, response, tip_floor, requirement, conditional = results(
        args.pp
    )
    print("host,colour,F444W,tip_sigma_mag,weight,apparent_SN_minus_tip_mag")
    apparent = obs.event_mean @ obs.apparent_sn - obs.apparent_tip
    for i, host in enumerate(HOSTS):
        print(
            f"{host},{obs.colours[i]:.3f},{int(obs.filters[i])},{obs.tip_sigma[i]:.3f},"
            f"{weights[i]:.12f},{apparent[i]:.8f}"
        )
    print(f"observed_contrast_mag={statistic:.12f}")
    print(f"force_minus_cepheid_only_rival_mag={response:.12f}")
    print(f"tip_only_sigma_mag={tip_floor:.12f}")
    print(f"tip_only_one_sided_5pct_power={power(response, tip_floor):.9f}")
    print(f"required_sigma_for_90pct_power_mag={requirement:.12f}")
    for name, result in conditional.items():
        for key, value in result.items():
            print(f"{name}_{key}_mag={value:.12f}")
        print(
            f"{name}_optimal_one_sided_5pct_power="
            f"{power(response, result['optimal_sigma']):.9f}"
        )
    stresses = sensitivities(obs, weights) | transfer_sensitivities(weights)
    if args.r22 is not None:
        stresses.update(field_masks(args.r22, weights, response))
    for key, value in stresses.items():
        print(f"{key}_mag={value:.12f}")


if __name__ == "__main__":
    main()
