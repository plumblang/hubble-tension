#!/usr/bin/env python3
"""Recompute published background targets with independent CAMB and CLASS backends."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np


def camb_points():
    import camb

    # Columns: H0, omega_b, omega_c, N_eff, w0, wa. Sources in the analysis READMEs.
    points = {
        "ACT P-ACT-LB radiation": (66.86827166, .02235638308, .1146573917, 2.833508707, -1, 0),
        "Planck 7.17": (66.86, .022341, .11726, 2.914, -1, 0),
        "Planck 7.11": (67.59, .022244, .11919, 3.050, -1, 0),
        "DESI full CMB": (67.51241299, .02223616255, .1190431673, 3.044, -.8410696450, -.6038280614),
        "DESI early CMB": (67.49499384, .02231444430, .1186718425, 3.044, -.8531911635, -.5216007968),
        "Planck 18.14": (68.30, .022398, .11992, 3.046, -.967, -.237),
        "Planck LCDM": (67.32, .022383, .12011, 3.046, -1, 0),
    }
    print("CAMB", camb.__version__, "r_drag, r_star [Mpc], 100 theta_star, z_star, z_drag, age [Gyr], H(0.51) [km/s/Mpc]")
    for name, (H0, b, cdm, n, w, wa) in points.items():
        p = camb.CAMBparams()
        p.set_cosmology(H0=H0, ombh2=b, omch2=cdm, nnu=n, mnu=.06)
        p.set_dark_energy(w=w, wa=wa, dark_energy_model="ppf")
        background = camb.get_background(p)
        derived = background.get_derived_params()
        print(name, *(derived[k] for k in ("rdrag", "rstar", "thetastar", "zstar", "zdrag", "age")),
              background.hubble_parameter(.51))


def run_class(binary, name, h, b, cdm, n_ur, mechanism):
    with tempfile.TemporaryDirectory() as directory:
        directory = Path(directory)
        settings = {
            "h": h, "omega_b": b, "omega_cdm": cdm, "N_ncdm": 1, "m_ncdm": .06,
            "N_ur": n_ur, "T_cmb": 2.7255, "YHe": "BBN", "recombination": "HyRec",
            "background_verbose": 1, "thermodynamics_verbose": 1, "write background": "yes",
            "root": str(directory / "reference_"), **mechanism,
        }
        ini = directory / "reference.ini"
        ini.write_text("".join(f"{key} = {value}\n" for key, value in settings.items()))
        log = subprocess.check_output([str(binary.resolve()), str(ini)], cwd=directory, text=True)
        print(name, log)
        (table,) = directory.glob("*background.dat")
        header = next(line for line in table.open() if re.match(r"^#\s+1:z\s", line))
        cols = {label.strip(): int(i) - 1 for i, label in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
        values = np.loadtxt(table)
        order = np.argsort(values[:, cols["z"]])

        def interpolate(label, z):
            return np.interp(z, values[order, cols["z"]], values[order, cols[label]])

        rd = float(re.search(r"comoving sound horizon rs = ([.\d]+)", log)[1])
        print(name, "H(0.51) [km/s/Mpc]", 299792.458 * interpolate("H [1/Mpc]", .51),
              "D_M(0.8)/r_drag", interpolate("comov. dist.", .8) / rd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camb", action="store_true")
    parser.add_argument("--class-public", type=Path)
    parser.add_argument("--class-ede", type=Path)
    args = parser.parse_args()
    if args.camb:
        camb_points()
    if args.class_public:
        run_class(args.class_public, "ACT electron mass", .6949951035, .02269756303, .1199036898,
                  2.0308, {"varying_fundamental_constants": "instantaneous",
                           "varying_transition_redshift": 50, "varying_me": 1.007901667})
    if args.class_ede:
        for name, h, b, cdm, logz, fraction, angle in [
            ("Jhaveri", .7087, .022606, .12736, 3.54, .09, 2.76),
            ("Poulin with SH0ES", .7249, .02285, .1322, 3.563, .133, 2.716),
            ("Smith", .7219, .02253, .1306, 3.562, .122, 2.83),
        ]:
            run_class(args.class_ede, name, h, b, cdm, 2.0328,
                      {"Omega_Lambda": 0, "Omega_fld": 0, "Omega_scf": -1, "attractor_ic_scf": "no",
                       "scf_parameters": "1, 1, 1, 1, 1, 0", "scf_tuning_index": 3,
                       "log10z_c": logz, "fEDE": fraction, "thetai_scf": angle, "n_scf": 3, "CC_scf": 1})
    if not any(vars(args).values()):
        parser.error("select a reference backend")
