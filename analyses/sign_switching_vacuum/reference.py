"""Reproduce the abrupt flat background from an upstream CLASS thermal history.

Usage: python reference.py CLASS_BINARY baseline_BS_switch.bestfit
Source: Zenodo 21277319, SignSwitch/CMB_BAO_SNe/SignSwitch/.
Requires NumPy and SciPy. No cosmological likelihood or spectra are run.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import PchipInterpolator


def read(data, stem):
    return json.loads((data / (stem + ".json")).read_text())

def observed(data, stem, labels):
    rows = read(data, stem)["rows"]
    if [r["label"] for r in rows] != labels:
        raise ValueError(f"row order differs from axis manifest in {stem}")
    return np.array([float(r["values"]["value"]) for r in rows])

def covariance(data, stem, labels):
    matrix = read(data, stem)
    if matrix["labels"] != labels:
        raise ValueError(f"covariance order differs from axis manifest in {stem}")
    return np.array(matrix["entries"], dtype=float)


def run(binary, row, data, check_camb):
    h0 = row["H0"]
    zt = row["z_switch_lambda"]
    with TemporaryDirectory() as work:
        work = Path(work)
        settings = {
            "H0": h0, "omega_b": row["omega_b"], "omega_cdm": row["omega_cdm"],
            "N_ncdm": 1, "deg_ncdm": 3, "m_ncdm": row["m_ncdm"],
            "T_ncdm": 0.71611, "N_ur": 0.00441, "T_cmb": 2.7255,
            "tau_reio": row["tau_reio"], "sBBN file": "/external/bbn/sBBN_2025_primat.dat",
            "recombination": "HyRec", "write background": "yes",
            "root": work / "flat_", "background_verbose": 1, "thermodynamics_verbose": 1,
        }
        ini = work / "flat.ini"
        ini.write_text("".join(f"{k} = {v}\n" for k, v in settings.items()))
        proc = subprocess.run([str(binary.resolve()), str(ini)], text=True, capture_output=True, cwd=work)
        if proc.returncode:
            raise RuntimeError(proc.stdout + proc.stderr)
        log = proc.stdout
        print(log.splitlines()[0])
        (table,) = work.glob("*background.dat")
        with table.open() as stream:
            header = next(line for line in stream if re.match(r"^#\s+1:z\s", line))
        cols = {name.strip(): int(i) - 1 for i, name in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
        tab = np.loadtxt(table)[::-1]
    c = 299792.458  # km/s, exact SI value
    logz = np.log1p(tab[:, cols["z"]])
    flat_h = PchipInterpolator(logz, np.log(tab[:, cols["H [1/Mpc]"]]))
    rho_lambda = tab[0, cols["(.)rho_lambda"]]
    # Standard species at fixed a are independent of Lambda. CLASS tabulates
    # densities in (8 pi G / 3) units; the pre-switch change in H^2 is -2 rho_L.
    def hubble(log_z1, before):
        return np.sqrt(np.exp(2 * flat_h(log_z1)) - (2 * rho_lambda if before else 0))

    def integrate(start, end, fn):
        t = np.log1p(zt)
        edges = [start, *([t] if start < t < end else []), end]
        return sum(quad(lambda u: fn(u) / hubble(u, lo >= t), lo, hi, epsrel=1e-10)[0]
                   for lo, hi in zip(edges, edges[1:]))

    def distance(z):
        return integrate(0, np.log1p(z), np.exp)

    def value(pattern):
        return float(re.search(pattern, log)[1])

    zrec = value(r"maximum of visibility function\) at z = ([\d.]+)")
    zstar = value(r"crosses one at z_\* = ([\d.]+)")
    zd = value(r"baryon drag stops at z = ([\d.]+)")
    rs_rec = value(r"with comoving sound horizon = ([\d.]+)")
    rs_drag = value(r"comoving sound horizon rs = ([\d.]+)")
    rs_at = PchipInterpolator(logz, tab[:, cols["comov.snd.hrz."]])
    mpc_km = 3.0856775814913673e19
    sec_per_gyr = 365.25 * 86400 * 1e9
    age = integrate(0, logz[-1], lambda _: 1) * mpc_km / (c * sec_per_gyr)
    print(f"z_rec={zrec:.6f} z_star[tau=1]={zstar:.6f} z_drag={zd:.6f}")
    print(f"r_drag={rs_drag:.6f} r_rec={rs_rec:.6f} Mpc, age={age:.7f} Gyr")
    print(f"100 theta_rec={100 * rs_rec / distance(zrec):.7f}, "
          f"100 theta_star[tau=1]={100 * rs_at(np.log1p(zstar)) / distance(zstar):.7f}")
    for z in (0.51, 2.33, zt, 5.0):
        u = np.log1p(z)
        if z == zt:
            print(f"z_t={zt:g} H(z_t-)={c*hubble(u,False):.6f} H(z_t+)={c*hubble(u,True):.6f}")
        else:
            print(f"z={z:g} H={c*hubble(u,z>zt):.6f} km/s/Mpc D_M/r_drag={distance(z)/rs_drag:.7f}")

    if check_camb:
        import camb

        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=row["omega_b"], omch2=row["omega_cdm"],
                        num_massive_neutrinos=3, mnu=3 * row["m_ncdm"], nnu=3.044005,
                        tau=row["tau_reio"], YHe=row["YHe"])
        d = camb.get_background(p).get_derived_params()
        angle = 100 * d["rstar"] / distance(d["zstar"])
        print(f"CAMB {camb.__version__} z_star={d['zstar']:.6f} r_star={d['rstar']:.7f}"
              f" r_drag={d['rdrag']:.7f} 100 theta_star[switched]={angle:.7f}")
    if data is not None:
        bao = []
        bao_axes = read(data, "desi_dr2_bao.axes")["items"]
        bao_labels = [r["id"] for r in bao_axes]
        for item in bao_axes:
            z = float(item["coordinate"].removeprefix("z="))
            dm = distance(z) / rs_drag
            dh = 1 / (hubble(np.log1p(z), z > zt) * rs_drag)
            bao.append({"bao.d_m_over_r_d": dm, "bao.d_h_over_r_d": dh,
                        "bao.d_v_over_r_d": (z * dm**2 * dh)**(1/3)}[item["role"]])
        delta = np.asarray(bao) - observed(data, "desi_dr2_bao.table", bao_labels)
        print(f"DESI effective-redshift chi2={delta @ np.linalg.solve(covariance(data, 'desi_dr2_bao.cov', bao_labels), delta):.7f}")
        compare_supernovae(data, row["M"], distance)


def compare_supernovae(data, magnitude, distance):
    def axes(stem):
        return read(data, stem)["items"]

    cal_labels = [r["id"] for r in axes("pantheon_calibrator_axes")]
    calibrator = observed(data, "pantheon_calibrator_mean", cal_labels)[0]
    cal_cov = np.loadtxt(data / "pantheon_calibrator_cov.csv", delimiter=",", ndmin=2)
    cal_sigma = np.sqrt(cal_cov[0, 0])
    cal_low, cal_high = calibrator - 3 * cal_sigma, calibrator + 3 * cal_sigma
    print(f"Pantheon+ calibrator marginal at paper M: chi2={((magnitude - calibrator) / cal_sigma)**2:.7f} "
          f"budget-9 interval=[{cal_low:.7f},{cal_high:.7f}]")
    for name, budget in (("pantheon_disjoint", 40), ("dovekie_split", 27)):
        rows = axes(name + "_axes")
        redshifts = [float(r["coordinate"].removeprefix("z=")) for r in rows]
        mu = np.array([25 + 5 * np.log10((1 + z) * distance(z)) for z in redshifts])
        offsets = observed(data, name + "_means", [r["id"] for r in rows]) - mu
        cov = np.loadtxt(data / (name + "_cov.csv"), delimiter=",")
        w = np.linalg.solve(cov, np.ones(len(rows)))
        best = w @ offsets / w.sum()
        minimum = (offsets - best) @ np.linalg.solve(cov, offsets - best)
        interval = "empty"
        if minimum <= budget:
            halfwidth = np.sqrt((budget - minimum) / w.sum())
            interval = f"[{best-halfwidth:.7f},{best+halfwidth:.7f}]"
        print(f"{name} marginal optimum={best:.7f} chi2={minimum:.6f} interval={interval}")
        if name == "pantheon_disjoint":
            nearest = np.clip(best, cal_low, cal_high)
            print(f"Pantheon+ shape marginal at paper M: chi2={minimum + w.sum() * (magnitude - best)**2:.6f}, "
                  f"minimum inside calibrator budget={minimum + w.sum() * (nearest - best)**2:.6f}")
            cross = np.loadtxt(data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
            joint_cov = np.block([[cal_cov, cross], [cross.T, cov]])
            joint_offsets = np.r_[calibrator, offsets]
            joint_weights = np.linalg.solve(joint_cov, np.ones(len(joint_offsets)))
            joint_best = np.clip(joint_weights @ joint_offsets / joint_weights.sum(), -19.6, -19.1)
            residual = joint_offsets - joint_best
            joint_min = residual @ np.linalg.solve(joint_cov, residual)
            paper_residual = joint_offsets - magnitude
            print(f"Correlated 21-row Pantheon+ chi2 at paper M={paper_residual @ np.linalg.solve(joint_cov, paper_residual):.6f}, "
                  f"minimum={joint_min:.6f} at M={joint_best:.7f}")
        else:
            mb_labels = [r["id"] for r in axes("shoes_mb.axes")]
            r22 = observed(data, "shoes_mb.table", mb_labels)[0]
            r22_var = covariance(data, "shoes_mb.cov", mb_labels)[0, 0]
            print(f"Dovekie companion R22 marginal at paper M: chi2={(magnitude - r22)**2 / r22_var:.7f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    parser.add_argument("bestfit", type=Path)
    parser.add_argument("--std-data", type=Path, help="Plumb std/data directory for the compressed geometry checks")
    parser.add_argument("--camb", action="store_true", help="check the CAMB acoustic-endpoint convention")
    args = parser.parse_args()
    member = args.bestfit.read_bytes()
    print(f"{args.bestfit.name} sha256={hashlib.sha256(member).hexdigest()}")
    names, values = member.decode().splitlines()
    run(args.class_binary, dict(zip((v.strip() for v in names.lstrip("#").split(",")),
                                    map(float, values.split()), strict=True)), args.std_data, args.camb)
