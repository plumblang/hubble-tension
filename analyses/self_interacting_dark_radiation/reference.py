"""Replay the ACT SIDR background and compare equal-density transport in public CLASS."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

ARCHIVE_SHA256 = "26e27b81266c303c18c59ba5861b48aa1bb68ac40571dfdba653a009e8794914"
RELEASE = "p-actbase-l-b_sidr_class"


def minimum(archive):
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ARCHIVE_SHA256:
            raise ValueError("unexpected ACT SIDR archive digest")
    with tarfile.open(archive) as tar:
        rows = tar.extractfile(f"{RELEASE}/{RELEASE}.minimum").read().decode().splitlines()
    return {words[2]: words[1] for row in rows if (words := row.split()) and words[0].isdigit()}


def temperature_peak(spectrum, low, high):
    ell = max(range(low, high + 1), key=lambda index: spectrum[index][0])
    if ell in (low, high):
        raise ValueError(f"no interior TT peak in [{low}, {high}]")
    left, middle, right = (spectrum[index][0] for index in (ell - 1, ell, ell + 1))
    return ell + 0.5 * (left - right) / (left - 2 * middle + right)


def run_class(binary, point, density, transport):
    with tempfile.TemporaryDirectory() as directory:
        directory = Path(directory)
        settings = {
            "H0": point["H0"], "omega_b": point["omega_b"], "omega_cdm": point["omega_cdm"],
            "N_ncdm": 1, "m_ncdm": 0.06, "N_ur": 2.0308, "N_idr": density,
            "A_s": point["As"], "n_s": point["n_s"], "tau_reio": point["tau_reio"],
            "T_cmb": 2.7255, "YHe": point["YHe"], "recombination": "HyRec",
            "output": "tCl,pCl", "lensing": "no", "l_max_scalars": 2000,
            "l_logstep": 1.007, "l_linstep": 5, "l_max_ncdm": 24,
            "l_max_idr": 55, "l_max_ur": 35, "l_max_g": 40, "l_max_pol_g": 60,
            "format": "camb", "background_verbose": 1, "thermodynamics_verbose": 1,
            "root": str(directory / "spectra_"),
        }
        if density:
            settings["idr_nature"] = transport
        ini = directory / "reference.ini"
        ini.write_text("".join(f"{key} = {value}\n" for key, value in settings.items()))
        log = subprocess.check_output([str(binary), str(ini)], cwd=directory, text=True)
        for pattern in ("age = ", "comoving sound horizon rs = ", r"100\*theta_s = "):
            print(re.search(pattern + r"([\d.]+)", log)[1], end=" ")
        spectrum = {}
        for row in next(directory.glob("*cl.dat")).read_text().splitlines():
            if row and not row.startswith("#"):
                ell, tt, ee, *_ = map(float, row.split())
                spectrum[int(ell)] = (tt, ee)
        print(*(f"{v:.5f}" for v in (temperature_peak(spectrum, 1050, 1210),
              *spectrum[1500])))


def magnitude_intervals(point, data):
    """Profile the two marginal budgets at one cosmology; the joint audit uses cross-covariance."""
    import numpy as np

    def values(name):
        rows = json.loads((data / name).read_text())["rows"]
        return np.array([float(row["values"]["value"]) for row in rows])

    h = float(point["H0"]) / 100
    # CODATA 2022 G, exact SI h, k_B, c and the IAU parsec used by flrw_massive_nu.
    h100 = 1e5 / (1e6 * 648000 / math.pi * 149597870700)
    rho_crit = 3 * h100**2 / (8 * math.pi * 6.67430e-11)
    omega_gamma = (8 * math.pi**5 * (1.380649e-23 * 2.7255)**4 /
                   (15 * (6.62607015e-34)**3 * 299792458**5 * rho_crit))
    one_rel = omega_gamma * (7 / 8) * (4 / 11)**(4 / 3)
    om = (float(point["omega_b"]) + float(point["omega_cdm"]) + math.hypot(one_rel, .000644)) / h**2

    axes = json.loads((data / "pantheon_disjoint_axes.json").read_text())["items"]
    z = np.array([float(item["coordinate"].removeprefix("z=")) for item in axes])
    chi = np.zeros_like(z)
    for node, weight in ((.019855071751, .050614268145), (.101666761293, .111190517227),
                         (.237233795042, .156853322939), (.408282678752, .181341891689)):
        for u in (node, 1 - node):
            chi += weight / np.sqrt(om * (1 + z * u)**3 + 1 - om)
    mu = 25 + 5 * np.log10(2997.92458 / h * (1 + z) * z * chi)
    y = values("pantheon_disjoint_means.json") - mu
    cov = np.loadtxt(data / "pantheon_disjoint_cov.csv", delimiter=",")
    precision = np.linalg.solve(cov, np.ones_like(z))
    mb = y @ precision / precision.sum()
    residual = y - mb
    chi2_min = residual @ np.linalg.solve(cov, residual)
    half_width = math.sqrt((40 - chi2_min) / precision.sum())
    cal = values("pantheon_calibrator_mean.json")[0]
    cal_width = 3 * math.sqrt(float((data / "pantheon_calibrator_cov.csv").read_text()))
    print("calibrator M_B [mag]", cal - cal_width, cal + cal_width)
    print("retained SN M_B [mag]", mb - half_width, mb + half_width)
    print("separation [mag]", (cal - cal_width) - (mb + half_width))


def pisanti_deuterium(point):
    # Pisanti et al., arXiv:2011.11537v1 Eq. 14 and App. B. Rows increase
    # in omega_b power; columns increase in Delta N_eff power.
    coefficients = (
        (7.4930781e-4, 1.1653472e-4, 6.290673e-6, -7.4481692e-7),
        (-0.17962147, -0.029246304, -2.0550163e-3, 3.4355779e-4),
        (21.264426, 3.5653547, 0.29138904, -0.063198045),
        (-1485.3582, -255.00941, -23.025325, 6.1447324),
        (64085.229, 11250.861, 1086.7839, -344.1985),
        (-1.6828042e6, -302010.18, -30515.713, 11173.375),
        (2.4702764e7, 4.5304844e6, 471076.15, -195500.17),
        (-1.5564167e8, -2.9152507e7, -3.0818069e6, 1.4274025e6),
    )
    b = float(point["omega_b"])
    delta = 3.044 + float(point["N_idr"]) - 3.045
    if not (0.01 <= b <= 0.03 and -3 <= delta <= 3):
        raise ValueError("outside the published PArthENoPE fit domain")
    dh = sum(c * b**i * delta**j for i, row in enumerate(coefficients)
             for j, c in enumerate(row))
    print("PArthENoPE 10^5 D/H, Cooke chi2", 1e5 * dh, ((dh - 2.527e-5) / 3e-7)**2)


def camb_background(point):
    import camb

    params = camb.CAMBparams()
    params.set_cosmology(H0=float(point["H0"]), ombh2=float(point["omega_b"]),
                         omch2=float(point["omega_cdm"]), mnu=0.06,
                         nnu=3.044 + float(point["N_idr"]), YHe=float(point["YHe"]))
    result = camb.get_background(params)
    d = result.get_derived_params()
    print("CAMB", camb.__version__, "r_drag[Mpc], 100theta_*, age[Gyr], H(0.51)[km/s/Mpc]",
          d["rdrag"], d["thetastar"], d["age"], result.hubble_parameter(0.51))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    parser.add_argument("act_archive", type=Path)
    parser.add_argument("--camb", action="store_true", help="also check the background using CAMB")
    parser.add_argument("--pantheon-data", type=Path, help="profile both marginal magnitude budgets from Plumb std/data")
    args = parser.parse_args()
    point = minimum(args.act_archive)
    print("N_idr transport age[Gyr] r_drag[Mpc] 100theta_s ell_peak4 TT1500 EE1500 [microK^2]")
    # The 0.47 stress test uses the ACT coordinates and helium for both closures.
    for density in (0, float(point["N_idr"]), 0.47):
        for transport in (("none",) if density == 0 else ("fluid", "free_streaming")):
            print(density, transport, end=" ", flush=True)
            run_class(args.class_binary.resolve(), point, density, transport)
    pisanti_deuterium(point)
    if args.pantheon_data:
        magnitude_intervals(point, args.pantheon_data)
    if args.camb:
        camb_background(point)
