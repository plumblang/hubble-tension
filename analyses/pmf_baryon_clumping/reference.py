#!/usr/bin/env python3
"""Recompute the two acoustic endpoints with CAMB and the released MHD histories."""
import argparse
import json
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy import constants
from scipy.integrate import cumulative_trapezoid, quad

ARCHIVE_SHA256 = "0f466f8d0675954877be6e7fe7058457e665a0fb1df870d178ad6942794c9944"
# Jedamzik, Pogosian & Abel, arXiv:2503.09599v2, Table III, fields at z=10 in pG.
FIELDS = np.array([0, 4.45, 9.25, 19.3, 36.6])
# Table VI posterior marginal medians for the endpoint quantities, in
# z_drag, z_star, r_drag [Mpc], r_star [Mpc] order.
PUBLISHED_MEDIANS = {
    4.2: (1062.6, 1092.7, 147.06, 144.40),
    9.6: (1068.0, 1097.9, 146.20, 143.59),
}


def ionization_response(archive, z, field, realization=None):
    if not 0 <= field <= FIELDS[-1]:
        raise ValueError("field outside the released calibration")
    if field == 0:
        return np.zeros_like(z)
    upper = np.searchsorted(FIELDS, field)
    weight = (field - FIELDS[upper - 1]) / (FIELDS[upper] - FIELDS[upper - 1])
    response = np.zeros_like(z)
    for index, fraction in [(upper - 1, 1 - weight), (upper, weight)]:
        if index and fraction:
            suffix = f"_{realization}" if realization else "ave5"
            with archive.open(f"Data_files/m{index}{suffix}.dat") as stream:
                redshift, delta = np.loadtxt(stream, unpack=True)
            order = np.argsort(redshift)
            response += fraction * np.interp(z, redshift[order], delta[order], left=0, right=0)
    return response


def background(hubble, baryons, cdm, helium):
    import camb

    params = camb.CAMBparams()
    # Standard radiation and one massive neutrino, as in the Plumb acoustic calibration.
    params.set_cosmology(H0=hubble, ombh2=baryons, omch2=cdm, nnu=3.046, mnu=0.06, YHe=helium)
    params.Reion.Reionization = False  # CAMB uses no-reionization optical depth for these endpoints.
    return camb.get_background(params)


def endpoints(cosmo, z, optical_depth_rate, inverse_loading, response):
    rate = optical_depth_rate * (1 + response)
    def unity_redshift(integrand):
        depth = cumulative_trapezoid(integrand, z, initial=0)
        if np.any(np.diff(depth) < 0) or depth[-1] < 1:
            raise ValueError("optical-depth grid must monotonically bracket unity")
        return np.interp(1, depth, z)

    zd, zs = unity_redshift(rate * inverse_loading), unity_redshift(rate)
    rd, rs = cosmo.sound_horizon([zd, zs])
    theta100 = 100 * rs / ((1 + zs) * cosmo.angular_diameter_distance(zs))
    return np.array([zd, zs, rd, rs, theta100])


def run(archive, step):
    import camb

    # Section IV.1 MHD fiducial, then Table VI PL+DESI and PL+DESI+PP+M_b marginal medians.
    cases = [
        ("MHD fiducial", 67, 0.0224, 0.12, 0.24, FIELDS),
        ("PL+DESI", 68.52, 0.02248, 0.11882, None, [0, 4.2]),
        ("PL+DESI+PP+Mb", 69.93, 0.02279, 0.1192, None, [0, 9.25, 9.6]),
    ]
    print("CAMB", camb.__version__, "z_drag z_star r_drag[Mpc] r_star[Mpc] 100theta_star")
    for name, h0, baryons, cdm, helium, fields in cases:
        cosmo = background(h0, baryons, cdm, helium)
        z = np.arange(0, 1500 + step, step)
        opacity = cosmo.get_background_redshift_evolution(z, ["opacity"])["opacity"]
        rate = opacity / cosmo.h_of_z(z)
        inverse_loading = 4 * cosmo.get_Omega("photon") * (1 + z) / (3 * cosmo.get_Omega("baryon"))
        derived = cosmo.get_derived_params()
        print(name, "CAMB zero-field reference",
              *(f"{derived[k]:.5f}" for k in ["zdrag", "zstar", "rdrag", "rstar", "thetastar"]))
        for field in fields:
            result = endpoints(cosmo, z, rate, inverse_loading, ionization_response(archive, z, field))
            print(name, f"{field:g} pG", *(f"{v:.5f}" for v in result))
            if field == 0 and max(abs(result[:2] - [derived["zdrag"], derived["zstar"]])) > 0.1:
                raise ValueError("zero-field reconstruction disagrees with native CAMB redshifts")
            if field in PUBLISHED_MEDIANS:
                # Separate medians and ancillary settings allow small offsets
                # when all endpoints are evaluated at a single reconstructed point.
                np.testing.assert_allclose(result[:2], PUBLISHED_MEDIANS[field][:2], rtol=0, atol=1)
                np.testing.assert_allclose(result[2:4], PUBLISHED_MEDIANS[field][2:], rtol=0, atol=.1)
            if field == 9.25 and helium is not None:
                simulations = np.array([
                    endpoints(cosmo, z, rate, inverse_loading, ionization_response(archive, z, field, i))
                    for i in range(1, 6)
                ])
                for label, values in [("min", simulations.min(axis=0)), ("max", simulations.max(axis=0))]:
                    print(name, "9.25 pG individual histories", label, *(f"{v:.5f}" for v in values))
        print(name, "H(0.51) [km/s/Mpc]", f"{cosmo.hubble_parameter(.51):.5f}")


def late_background():
    point = json.loads(Path(__file__).with_name("witness.json").read_text())
    h, bc = float(point["little_h"]), float(point["bc"])
    hubble_100 = 100000 / (1e6 * constants.parsec)
    rho_crit = 3 * hubble_100**2 / (8 * np.pi * constants.G)
    rho_gamma = 4 * constants.Stefan_Boltzmann * 2.7255**4 / constants.c**3
    one_rel = rho_gamma / rho_crit * 7 / 8 * (4 / 11)**(4 / 3)
    return h, (bc + np.hypot(one_rel, .000644)) / h**2


def magnitude_intervals(data):
    """Invert each marginal budget for the common M_B at fixed cosmology."""
    h, om = late_background()
    def read(name):
        return json.loads((data / name).read_text())

    axes = read("pantheon_disjoint_axes.json")["items"]
    rows = read("pantheon_disjoint_means.json")["rows"]
    if [axis["id"] for axis in axes] != [row["label"] for row in rows]:
        raise ValueError("Pantheon+ axes and means disagree")
    z = np.array([float(axis["coordinate"].removeprefix("z=")) for axis in axes])
    x = [quad(lambda t: (om * (1 + t)**3 + 1 - om)**-.5, 0, zz)[0] for zz in z]
    dl = constants.c / 1000 / (100 * h) * (1 + z) * x
    offsets = np.array([float(row["values"]["value"]) for row in rows]) - 25 - 5 * np.log10(dl)
    shape_cov = np.loadtxt(data / "pantheon_disjoint_cov.csv", delimiter=",")
    unit_weight = np.linalg.solve(shape_cov, np.ones_like(z))
    shape_mean = unit_weight @ offsets / sum(unit_weight)
    residual = offsets - shape_mean
    min_chi2 = residual @ np.linalg.solve(shape_cov, residual)
    shape_half_width = np.sqrt((40 - min_chi2) / sum(unit_weight))
    shape = shape_mean + np.array([-1, 1]) * shape_half_width

    cal_mean = float(read("pantheon_calibrator_mean.json")["rows"][0]["values"]["value"])
    cal_var = float(np.loadtxt(data / "pantheon_calibrator_cov.csv"))
    cal = cal_mean + np.array([-1, 1]) * np.sqrt(9 * cal_var)
    print("Calibrator and retained-shape magnitude intervals [mag]")
    print("calibrator", *(f"{x:.10f}" for x in cal))
    print("shape", *(f"{x:.10f}" for x in shape))
    print("separation [mag]", f"{cal[0] - shape[1]:.10f}")


def dovekie_shape(cache):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    import project_dovekie as des

    survey, z, zhel, observed, _, weight = des.load_dovekie(cache / "dovekie")
    h, om = late_background()
    centres, data, _, precision, *_ = des.build_split_bins(survey, z, zhel, observed, weight)
    _, event_prediction, *_ = des.build_split_bins(
        survey, z, zhel, des.mu_model(z, zhel, om, -1, 0, 100*h), weight
    )
    centre_prediction = des.mu_model(centres, centres, om, -1, 0, 100*h)
    for label, prediction in [("bin centres", centre_prediction), ("projected events", event_prediction)]:
        residual = data - prediction
        offset = np.sum(precision @ residual) / np.sum(precision)
        centered = residual - offset
        print(f"Dovekie ({label}): offset={offset:.6f} mag chi2={centered @ precision @ centered:.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="ionization.zip from Zenodo record 17448309")
    parser.add_argument("--pantheon-data", type=Path, help="std/data containing the same-release calibration")
    parser.add_argument("--sn-cache", type=Path, help="study cache containing dovekie/")
    parser.add_argument("--step", type=float, default=.25, help="optical-depth quadrature redshift step")
    args = parser.parse_args()
    if not np.isfinite(args.step) or args.step <= 0:
        parser.error("use a finite positive redshift step")
    if args.archive is None and args.pantheon_data is None and args.sn_cache is None:
        parser.error("supply the ionization archive, --pantheon-data or --sn-cache")
    if args.archive:
        if sha256(args.archive.read_bytes()).hexdigest() != ARCHIVE_SHA256:
            parser.error("unexpected ionization.zip SHA-256")
        with ZipFile(args.archive) as archive:
            run(archive, args.step)
    if args.pantheon_data:
        magnitude_intervals(args.pantheon_data)
    if args.sn_cache:
        dovekie_shape(args.sn_cache)
