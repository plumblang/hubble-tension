#!/usr/bin/env python3
"""Evaluate the entropy history and replay published background targets with CLASS-WZDR."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from scipy.constants import G, Stefan_Boltzmann, c, parsec
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kv


# (H0, omega_b, omega_cdm, N_IR, log10 z_t, neutrino mass per state).
# Aloni et al., Tables VII and VIII. World Cup, Zenodo 21277319,
# WZDR/{CMB_BAO_SNe,CMB_BAO_SNe_Mb}/WZDR/baseline_{BS,BSM}_WZDR.bestfit.
POINTS = {
    "Aloni D": (69.1, .022533, .12320, .23, 4.30, .06),
    "Aloni D+": (71.4, .022718, .12880, .59, 4.27, .06),
    "World Cup A": (68.64361, .02242740, .1186954, .02815885, 4.276295, .0008804848),
    "World Cup A+B": (70.36112, .02253979, .1229811, .3066251, 4.294773, .0006762947),
}

# Same optimizer rows, columns ln(10^10 A_s), n_s, tau_reio.
PERTURBATIONS = {
    "Aloni D": (3.049, .9724, .0565),
    "Aloni D+": (3.053, .9801, .0587),
    "World Cup A": (3.058549, .9741777, .06270574),
    "World Cup A+B": (3.059353, .9831490, .06228582),
}


def fluid(y, ratio):
    """Aloni A4, A7, A8, A10 and A11. y=a/a_t; return N/N_IR, w and c_s^2."""
    if y == 0:
        return (1 + ratio)**(-1/3), 1/3, 1/3
    if y > 100:
        return 1., 1/3, 1/3

    def moments(x):
        pressure = x*x*kv(2, x)/2
        return pressure + x**3*kv(1, x)/6, pressure

    def entropy(x):
        rho, pressure = moments(x)
        return 1 + ratio*(3*rho + pressure)/4

    x = y * brentq(lambda t: t**3 - entropy(t*y), .99, (1 + ratio)**(1/3) + .01)
    rho, pressure = moments(x)
    density = (1 + ratio*rho) / entropy(x)**(4/3)
    w = (1 + ratio*pressure)/(3*(1 + ratio*rho))
    cs2 = 1/3 - ratio*x*x*pressure/(36*(1 + ratio*(3*rho/4 + (1/4 + x*x/12)*pressure)))
    return density, w, cs2


def geometry(point):
    """Independent quadrature of the original WZDR diagnostic geometry and standard epoch fits."""
    h0, b, cdm, n_ir, log_zt, _ = point
    h, bc = h0 / 100, b + cdm
    photon = (4*Stefan_Boltzmann*2.7255**4/c**3) * (8*np.pi*G/3)/(100000/(1e6*parsec))**2
    one = photon * (7/8) * (4/11)**(4/3)
    light = photon + (3.044-1)*one
    vacuum = h*h - bc - light - np.hypot(one, .000644) - one*n_ir
    at = 1/(1 + 10**log_zt)

    def q(a):
        return light + np.hypot(one, .000644*a) + bc*a + vacuum*a**4 + one*n_ir*fluid(a/at, 8/7)[0]

    def rs(z):
        return c/100000 * quad(lambda a: 1/np.sqrt(3*(1+3*b*a/(4*photon))*q(a)),
                               0, 1/(1+z), epsabs=1e-12)[0]

    zd = (1+428.169*b**.256459*bc**.616388+925.56*bc**.751615)/bc**.714129 + .1
    zs = (391.672*bc**-.372296+937.422*b**-.97966)/(bc**-.0192951*b**-.93681)+bc**-.731631+1.14
    dm = c/100000*quad(lambda x: 2*x/np.sqrt(q(x*x)), 1/np.sqrt(1+zs), 1, epsabs=1e-12)[0]
    # Aloni Eq. (6) relative to a constant fluid matched to the late radiation.
    def q_with(a, n):
        return light + np.hypot(one, .000644*a) + bc*a + vacuum*a**4 + one*n

    phase_time = c/100000*quad(lambda a: 1/np.sqrt(q(a)) - 1/np.sqrt(q_with(a, n_ir)),
                               0, 1/(1+zs))[0]
    # Missing early-tail sensitivity under a specified choice of donor background:
    # remove the UV radiation entirely before the lowest illustrative injection z.
    a_inject = 1/(1 + 10**4.8)
    tail = c/100000*quad(lambda a: (1/np.sqrt(q_with(a, 0))-1/np.sqrt(q(a)))
                         /np.sqrt(3*(1+3*b*a/(4*photon))), 0, a_inject)[0]
    return rs(zd), 100*rs(zs)/dm, phase_time, tail


def supernovae(data_dir):
    """Profile a common additive magnitude in each alternative SN reduction at D+."""
    h0, b, cdm, *_ = POINTS["Aloni D+"]
    gamma = (4*Stefan_Boltzmann*2.7255**4/c**3) * (8*np.pi*G/3)/(100000/(1e6*parsec))**2
    neutrino = np.hypot(.000644, gamma*(7/8)*(4/11)**(4/3))
    om = (b + cdm + neutrino)/(h0/100)**2
    for prefix in ("pantheon_disjoint", "dovekie_split"):
        axes = json.loads((data_dir / f"{prefix}_axes.json").read_text())["items"]
        rows = json.loads((data_dir / f"{prefix}_means.json").read_text())["rows"]
        assert [a["id"] for a in axes] == [r["label"] for r in rows]
        covariance = np.loadtxt(data_dir / f"{prefix}_cov.csv", delimiter=",")
        zs = np.array([float(a["coordinate"].removeprefix("z=")) for a in axes])
        obs = np.array([float(r["values"]["value"]) for r in rows])
        chi = np.array([quad(lambda u: 1/np.sqrt(om*(1+u)**3+1-om), 0, z)[0] for z in zs])
        residual = obs - (25 + 5*np.log10((1+zs)*(c/1000)/h0*chi))
        weights = np.linalg.solve(covariance, np.ones(len(rows)))
        offset = (weights@residual)/weights.sum()
        centered = residual - offset
        chi2 = centered @ np.linalg.solve(covariance, centered)
        print(f"  {prefix}: offset {offset:.8f}, minimum chi2 {chi2:.7f}")
        if prefix == "pantheon_disjoint":
            print(f"  shape chi2 at original Pantheon magnitude: {chi2 + weights.sum()*(-19.307-offset)**2:.6f}")
            calibrator = json.loads((data_dir / "pantheon_calibrator_mean.json").read_text())
            center = float(calibrator["rows"][0]["values"]["value"])
            variance = np.loadtxt(data_dir / "pantheon_calibrator_cov.csv", ndmin=2)
            cross = np.loadtxt(data_dir / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
            joint_cov = np.block([[variance, cross], [cross.T, covariance]])
            values = np.r_[center, residual]
            joint_weights = np.linalg.solve(joint_cov, np.ones(len(values)))
            common = joint_weights @ values / joint_weights.sum()
            for label, magnitude in (("supplied witness", -19.318731), ("joint GLS", common)):
                diff = values - magnitude
                full_chi2 = diff @ np.linalg.solve(joint_cov, diff)
                ladder_chi2 = diff[0]**2 / variance[0, 0]
                print(f"  {label}: M_B {magnitude:.8f}, calibrator marginal chi2 {ladder_chi2:.5f}, "
                      f"joint 21-row chi2 {full_chi2:.5f}")


def standard_bbn_deuterium(baryons):
    # Pisanti et al. Eq. (14), Appendix B, constant column in Delta N_eff.
    # The Aloni D+ bath appears after BBN, so only omega_b enters here.
    coefficients = (
        7.4930781e-4, -0.17962147, 21.264426, -1485.3582,
        64085.229, -1.6828042e6, 2.4702764e7, -1.5564167e8,
    )
    dh = np.polynomial.polynomial.polyval(baryons, coefficients)
    print(f"  PArthENoPE 10^5 D/H {1e5*dh:.5f}, Cooke chi2 {((dh - 2.527e-5)/3e-7)**2:.4f}")


def class_background(binary, name, point, aloni_recombination):
    h0, b, cdm, n_ir, log_zt, mass = point
    modern = name.startswith("World Cup")
    ratio = 7/4 if modern else 8/7
    log_as, ns, tau = PERTURBATIONS[name]
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        args = {
            "H0": h0, "omega_b": b, "omega_cdm": cdm, "N_ur": .00441 if modern else 2.0308,
            "T_ncdm": .71611, "m_ncdm": mass, "deg_ncdm": 3 if modern else 1, "N_ncdm": 1,
            "N_wzdr": n_ir, "log10_zt_wzdr": log_zt, "rg_wzdr": ratio,
            "g2_wzdr": 2 if modern else 7/4, "spinstat_wzdr": -1, "use_wzdr_PSD": "no",
            "wzdr_no_bbn": "yes", "T_cmb": 2.7255, "YHe": "BBN",
            "sBBN file": Path("/external/bbn") / ("sBBN_2025_primat.dat" if modern else "sBBN_2017.dat"),
            "recombination": "HyRec" if modern else aloni_recombination,
            "A_s": 1e-10*np.exp(log_as), "n_s": ns, "tau_reio": tau, "output": "mPk",
            "P_k_max_h/Mpc": 5, "fourier_verbose": 1, "thermodynamics_verbose": 1, "write background": "yes", "root": tmp/"ref_",
        }
        ini = tmp/"ref.ini"
        ini.write_text("".join(f"{k} = {v}\n" for k, v in args.items()))
        run = subprocess.run([binary, ini], text=True, cwd=tmp, capture_output=True,
                             env={**os.environ, "OMP_NUM_THREADS": "1"})
        if run.returncode:
            raise RuntimeError(run.stdout + run.stderr)
        log = run.stdout
        def reported(key):
            return float(re.search(re.escape(key) + r" = ([\d.]+)", log)[1])

        (table,) = tmp.glob("*background.dat")
        with table.open() as stream:
            header = next(line for line in stream if re.match(r"^#\s+1:z\s", line))
        columns = {key.strip(): int(index) - 1 for index, key in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
        data = np.loadtxt(table)
        order = np.argsort(data[:, columns["z"]])
        zs = data[order, columns["z"]]
        zt = 10**log_zt
        interpolated = [np.interp(zt, zs, data[order, columns["(.)"+key+"_wzdr"]])
                        for key in ("N", "w", "cs2")]
        exact = np.array(fluid(1, ratio))*[n_ir, 1, 1]
        values = ", ".join(f"{v:.7f}" for v in interpolated)
        print(f"  at z_t CLASS N,w,cs2 ({values}); max difference from entropy solution "
              f"{max(abs(interpolated-exact)):.3g}")
        sigma8 = float(re.search(r"sigma8=([\d.]+) for total matter", log)[1])
        omega_m = data[order[0], columns["Omega_m(z)"]]
        print(f"  CLASS sigma8 {sigma8:.6f}, S8 {sigma8*np.sqrt(omega_m/.3):.6f}")
        print(f"  CLASS r_drag {reported('comoving sound horizon rs'):.5f} Mpc, "
              f"100 theta_s {reported('sound horizon angle 100*theta_s'):.6f}, "
              f"100 theta_* {reported('giving an angle 100*theta_*'):.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--class", dest="binary", type=Path, help="class-wzdr-new executable")
    parser.add_argument("--std-data", type=Path, help="pinned Plumb std/data directory for the SN check")
    parser.add_argument("--aloni-recombination", choices=["HyRec", "RECFAST"], default="HyRec")
    opt = parser.parse_args()
    if opt.std_data:
        supernovae(opt.std_data)
    # For rho proportional to N/a^4, conservation gives d ln N/d ln a = 1 - 3w.
    errors = []
    for y in np.geomspace(.001, 40., 101):
        np.testing.assert_allclose(fluid(y, 0), (1, 1/3, 1/3), rtol=0, atol=1e-14)
        upper = fluid(y*np.exp(1e-4), 8/7)[0]
        lower = fluid(y*np.exp(-1e-4), 8/7)[0]
        errors.append(abs(np.log(upper/lower)/2e-4 - (1-3*fluid(y, 8/7)[1])))
    if max(errors) > 1e-8:
        raise ValueError("WZDR entropy history failed the continuity check")
    print(f"Sampled maximum continuity residual: {max(errors):.3g}")
    for label, point in POINTS.items():
        print(label)
        if label.startswith("Aloni"):
            rd, theta, phase_time, tail = geometry(point)
            print(f"  fixed-epoch diagnostic r_drag {rd:.5f} Mpc, 100 theta {theta:.6f}; "
                  f"N_UV {point[3]*fluid(0,8/7)[0]:.6f}")
            print(f"  WZDR minus late-matched SIDR conformal time {phase_time:.6f} Mpc, "
                  f"pre-production sound-integral sensitivity {tail:.6f} Mpc")
            standard_bbn_deuterium(point[1])
        if opt.binary:
            class_background(opt.binary.resolve(), label, point, opt.aloni_recombination)
