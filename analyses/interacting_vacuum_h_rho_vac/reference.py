#!/usr/bin/env python3
"""Check the homogeneous solutions with public CLASS, independently of the Plumb quadrature."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np
from scipy.integrate import quad


C = 299792.458  # km/s
OMEGA_GAMMA = 2.47298e-5  # T_CMB = 2.7255 K
# Kaeonikhom et al., Fig. 6 at z = 0.51, read from the vector curves.
FIGURE_RATIOS = {
    -.2: (18.24, 15.84, 17.40),
    0: (18.91, 16.25, 17.98),
    .2: (19.45, 16.56, 18.43),
}


def class_background(binary, name, h, b, cdm_eff, w_eff, neutrinos):
    # The interacting and uncoupled fluids have identical total homogeneous
    # stress-energy after this change of coordinates. Their perturbations differ.
    with tempfile.TemporaryDirectory() as directory:
        directory = Path(directory)
        settings = {
            "h": h, "omega_b": b, "Omega_cdm": cdm_eff, "T_cmb": 2.7255,
            "Omega_Lambda": 0, "w0_fld": w_eff, "wa_fld": 0,
            "background_verbose": 1, "thermodynamics_verbose": 1,
            "write background": "yes", "recombination": "HyRec",
            "root": directory / "test_", **neutrinos,
        }
        ini = directory / "check.ini"
        ini.write_text("".join(f"{key} = {value}\n" for key, value in settings.items()))
        job = subprocess.run([str(binary), str(ini)], text=True, cwd=directory,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if job.returncode:
            raise RuntimeError(job.stdout)
        log = job.stdout
        (background,) = directory.glob("*background.dat")
        header = next(line for line in background.open() if re.match(r"^#\s+1:z\s", line))
        cols = {key.strip(): int(i) - 1 for i, key in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
        values = np.loadtxt(background)
        values = values[np.argsort(values[:, cols["z"]])]

        def at(label, z):
            return np.interp(z, values[:, cols["z"]], values[:, cols[label]])

        print(name)
        for line in log.splitlines():
            if any(token in line for token in ("age =", "comoving sound horizon", "100*theta", "redshift z")):
                print(" ", line.strip())
        drag_log = log.split("baryon drag", 1)[1]
        rd = float(re.search(r"comoving sound horizon rs = ([.\d]+)", drag_log)[1])
        z = .51
        dm = at("comov. dist.", z)
        dh = 1 / at("H [1/Mpc]", z)
        dv = (z * dm**2 * dh)**(1 / 3)
        print(f"  z={z}: H={C/dh:.5f}, Fig. 6 transverse, radial, volume =",
              *(round(x / (rd * np.sqrt(z)), 5) for x in (dm, z * dh, dv)))


def exact_vacuum(beta):
    h, b, cdm = .6732, .02237, .1200
    rad = OMEGA_GAMMA * (1 + 7/8 * (4/11)**(4/3) * 3.046)
    vac = h*h - b - cdm - rad
    eff = cdm + beta / (3 + beta) * vac
    return h, b, eff / h**2, -1 - beta/3


def geometry(h, b, cdm_eff, w, neff):
    matter = b + cdm_eff * h**2
    rad = OMEGA_GAMMA * (1 + 7/8 * (4/11)**(4/3) * neff)
    dark = h**2 - rad - matter

    def hubble(z):
        return 100 * np.sqrt(rad*(1+z)**4 + matter*(1+z)**3 + dark*(1+z)**(3*(1+w)))

    def dm(z):
        return C * quad(lambda u: 1/hubble(u), 0, z)[0]

    # Aizpuru et al., Eq. A2, with the study's +0.1 CAMB offset.
    z_drag = (1 + 428.169*b**.256459*matter**.616388 + 925.56*matter**.751615) / matter**.714129 + .1
    rd = C/100 * quad(lambda a: 1/np.sqrt(3*(1 + 3*b*a/(4*OMEGA_GAMMA))*(rad+matter*a)),
                      0, 1/(1+z_drag))[0]
    return hubble, dm, rd


def sn_offset(std_data, label, dm):
    import json

    axes = json.loads((std_data / "pantheon_disjoint_axes.json").read_text())["items"]
    table = json.loads((std_data / "pantheon_disjoint_means.json").read_text())["rows"]
    cov = np.loadtxt(std_data / "pantheon_disjoint_cov.csv", delimiter=",")
    z = np.array([float(row["coordinate"].split("=")[1]) for row in axes])
    fits = np.array([float(row["values"]["value"]) for row in table])
    mu = [25 + 5*np.log10((1+v)*dm(v)) for v in z]
    weight = np.linalg.solve(cov, np.ones(len(z)))
    offset = weight @ (fits-mu) / weight.sum()
    residual = fits - mu - offset
    chi2 = residual @ np.linalg.solve(cov, residual)
    half = np.sqrt((40 - chi2) / weight.sum())
    calibration = json.loads((std_data / "pantheon_calibrator_mean.json").read_text())
    mean = float(calibration["rows"][0]["values"]["value"])
    variance = np.loadtxt(std_data / "pantheon_calibrator_cov.csv", delimiter=",").item()
    lower = mean - 3*np.sqrt(variance)
    upper = mean + 3*np.sqrt(variance)
    print(f"{label}: shape M_B = {offset:.8f} mag, chi2 = {chi2:.5f}, "
          f"shape interval [{offset-half:.8f}, {offset+half:.8f}] mag, "
          f"calibrator interval [{lower:.10f}, {upper:.10f}] mag")
    # The marginal cuts use their own covariance blocks. The joint density at
    # a shared M_B also includes the released 1-by-20 cross-covariance.
    cross = np.loadtxt(std_data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
    joint_cov = np.block([[np.array([[variance]]), cross], [cross.T, cov]])
    data_minus_mu = np.r_[mean, fits-mu]
    joint_weights = np.linalg.solve(joint_cov, np.ones(len(data_minus_mu)))
    joint_offset = joint_weights @ data_minus_mu / joint_weights.sum()
    joint_residual = data_minus_mu - joint_offset
    joint_chi2 = joint_residual @ np.linalg.solve(joint_cov, joint_residual)
    print(f"  full 21-coordinate Gaussian: M_B = {joint_offset:.8f} mag, chi2 = {joint_chi2:.5f}")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--class-binary", type=Path)
    parser.add_argument("--std-data", type=Path)
    args = parser.parse_args()
    for beta, expected in FIGURE_RATIOS.items():
        hubble, dm, rd = geometry(*exact_vacuum(beta), 3.046)
        z = .51
        dh = C/hubble(z)
        dv = (z*dm(z)**2*dh)**(1/3)
        ratios = np.array([dm(z), z*dh, dv]) / (rd*np.sqrt(z))
        np.testing.assert_allclose(hubble(0), 67.32, rtol=0, atol=1e-10)
        np.testing.assert_allclose(ratios, expected, rtol=.0008, atol=0)
        print(f"Figure 6 beta={beta}: rd={rd:.6f} [Mpc], H({z})={hubble(z):.6f} [km/s/Mpc],",
              *(f"{x:.5f}" for x in ratios))
    w = -.999
    xi = -.07794967
    inferred_eff = .22723408 + xi * .72602419 / (3*w + xi)
    fluid_points = [
        ("A, printed map", .6845064, .02240715, .2523510, -.0005263423, .0001228973),
        ("A+B, printed map", .6932967, .02242210, .2447511, xi, .0002937901),
        ("A+B, physical-density reconstruction", .6932967, .02242210, inferred_eff, xi, .0002937901),
    ]
    if args.class_binary:
        binary = args.class_binary.resolve()
        for beta in (-.2, 0, .2):
            class_background(binary, f"Geodesic vacuum, beta={beta}", *exact_vacuum(beta), {"N_ur": 3.046})
        for label, h, b, eff, coupling, mass in fluid_points:
            class_background(binary, label, h, b, eff, w+coupling/3,
                             {"N_ur": .00441, "N_ncdm": 1, "deg_ncdm": 3, "T_ncdm": .71611,
                              "m_ncdm": mass, "sBBN file": "/external/bbn/sBBN_2025_primat.dat"})
    if args.std_data:
        for beta in (0, .2):
            _, dm, _ = geometry(*exact_vacuum(beta), 3.046)
            sn_offset(args.std_data, f"Figure 6 beta={beta}", dm)
        for label, h, b, eff, coupling, mass in (fluid_points[0], fluid_points[2]):
            _, dm, _ = geometry(h, b, eff, w+coupling/3, 3.044005)
            sn_offset(args.std_data, label, dm)
