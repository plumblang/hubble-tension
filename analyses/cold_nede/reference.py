"""Run the archived SH0ES-inclusive cosmology with its matching TriggerCLASS source."""
import argparse
from math import hypot, sqrt
from ast import literal_eval
from os import environ
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np
from scipy import constants
from scipy.integrate import quad
from scipy.optimize import brentq

REVISION = "c1fd794f24122522704f41654276a6f7a36e9011"


def fluid_diagnostics(p):
    h, b = p["h"], p["omega_b"]
    bc = b + p["omega_cdm"]
    # std thermo and recombination modules. The HyRec fitted endpoints
    # below use the Aizpuru et al. Appendix A coefficients and std offsets.
    speed = constants.c / 1000
    h100_si = 100000 / (1e6 * constants.parsec)
    photon = (4 * constants.Stefan_Boltzmann * 2.7255**4 / constants.c**3
              / (3 * h100_si**2 / (8 * np.pi * constants.G)))
    rel = photon * 7/8 * (4/11)**(4/3)
    light = photon + (3.046 - 1) * rel
    vacuum = h*h - bc - light - hypot(rel, .000644)
    ht2 = (.2 * 10**p["log10mass"] * speed / 100)**2
    amplitude = p["frac_EDE"] * ht2

    def base(a):
        return light + hypot(rel, .000644 * a) + bc * a + vacuum * a**4

    xstar = brentq(lambda x: base(1/x)*x**4 - amplitude/x**5 - (1-p["frac_EDE"])*ht2, 100, 100000)
    at = 1/xstar
    today = amplitude * at**5

    def q(a):
        fluid = amplitude * a**4 if a <= at else today / a
        return base(a) - today * a**4 + fluid

    zd = (1 + 428.169*b**.256459*bc**.616388 + 925.56*bc**.751615)/bc**.714129 + .1
    zs = (391.672*bc**-.372296 + 937.422*b**-.97966)/(bc**-.0192951*b**-.93681) + bc**-.731631 + 1.14

    def sound(z):
        a = 1/(1+z)
        return speed/100 * quad(lambda u: 1/sqrt(3*(1+3*b*u/(4*photon))*q(u)), 0, a,
                                points=[at] if at < a else [])[0]

    a_rec = 1/(1+zs)
    dm = speed/100 * quad(lambda a: 1/sqrt(q(a)), a_rec, 1, points=[at] if at > a_rec else [])[0]
    om = (bc + hypot(rel, .000644)) / h**2

    def expansion(z):
        return sqrt(om*(1+z)**3 + 1 - om)

    dm08 = speed/(100*h) * quad(lambda z: 1/expansion(z), 0, .8)[0]
    age = 2*np.arcsinh(sqrt((1-om)/om))/(3*sqrt(1-om)*h*h100_si*1e9*constants.Julian_year)
    print(f"Fluid z_transition={xstar-1:.5f}, f_transition={amplitude*at**4/q(at):.8f}, "
          f"f(a=1e-9)={amplitude*1e-36/q(1e-9):.4g}")
    print(f"Fluid z_drag={zd:.5f}, r_drag={sound(zd):.5f} Mpc, z_star={zs:.5f}, "
          f"100theta={100*sound(zs)/dm:.6f}, D_M(0.8)/r_d={dm08/sound(zd):.6f}")
    print(f"Late matter-Lambda H(0.51)={100*h*expansion(.51):.5f} km/s/Mpc, age={age:.6f} Gyr")


def archived_point(checkout, fixed_mass=False):
    tree = checkout / "montepython_tree"
    header, row = (tree / "bestfit/runNEDE_base_wH0.bestfit").read_text().splitlines()
    p = dict(zip(map(str.strip, header.lstrip("#").split(",")), map(float, row.split()), strict=True))
    if fixed_mass:
        # Niedermann and Sloth, arXiv:2006.06686v3, Table I, NEDE w/o H0.
        p = {"h": .695, "omega_b": .02271, "omega_cdm": .1254, "ln10^{10}A_s": 3.058,
             "n_s": .9794, "tau_reio": .0558, "frac_EDE": .072, "log10mass": 2.58,
             "z_decay": 5110, "rs_d": 143.8, "sigma8": .826}
    return p


def solver_settings(checkout, p):
    tree = checkout / "montepython_tree"
    settings = {name: p[name] for name in ("h", "omega_b", "omega_cdm", "ln10^{10}A_s", "n_s", "tau_reio")}
    for line in (tree / "input/runNEDE_base_wH0.param").read_text().splitlines():
        match = re.fullmatch(r"data\.cosmo_arguments\['([^']+)'\]\s*=\s*(.+)", line)
        if match:
            key, value = match.groups()
            settings[key] = (checkout / "bbn/sBBN_2017.dat") if key == "sBBN file" else literal_eval(value)
    # montepython/data.py translates frac_EDE and log10mass to the pre-decay
    # density in today's critical units and the trigger mass in inverse Mpc.
    mass = 10 ** p["log10mass"]
    hstar = settings["Bubble_trigger_H_over_m"] * mass
    settings.update({"EDE2_clock_mass": mass, "Omega_EDE2": p["frac_EDE"] * (hstar * 299792.458 / (100 * p["h"]))**2,
                     "thermodynamics_verbose": 1, "nonlinear_verbose": 1, "write background": "yes"})
    return settings


def run(checkout, fixed_mass):
    checkout = checkout.resolve()
    commit = subprocess.check_output(["git", "-C", checkout, "rev-parse", "HEAD"], text=True).strip()
    if commit != REVISION:
        raise ValueError(f"expected TriggerCLASS {REVISION}, found {commit}")
    p = archived_point(checkout, fixed_mass)
    fluid_diagnostics(p)
    settings = solver_settings(checkout, p)
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        settings["root"] = directory / "nede_"
        ini = directory / "reference.ini"
        ini.write_text("".join(f"{k} = {v}\n" for k, v in settings.items()))
        result = subprocess.run([checkout / "class", ini], cwd=checkout, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**environ, "OMP_NUM_THREADS": "1"})
        if result.returncode:
            raise RuntimeError(result.stdout)
        log = result.stdout
        for line in log.splitlines():
            if any(key in line for key in ("decayed at redshift", "e.o.s. NEDE", "age = ", "sigma8=",
                                           "recombination at z", "baryon drag", "comoving sound horizon",
                                           "100*theta_s", "Helium fraction")):
                print(line.strip())
        (background,) = directory.glob("*background.dat")
        with background.open() as f:
            header = next(line for line in f if re.match(r"^#\s+1:z\s", line))
        columns = {key.strip(): int(i) - 1 for i, key in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
        data = np.loadtxt(background)
        data = data[np.argsort(data[:, columns["z"]])]
        redshifts = data[:, columns["z"]]

        def at(key, z):
            return np.interp(z, redshifts, data[:, columns[key]])

        z_decay = float(re.findall(r"decayed at redshift: ([\d.]+)", log)[-1])
        half_scale = (1 + z_decay) / 2 - 1
        # After a doubling in scale factor, w = 2/3 predicts a density ratio of 1/32.
        ratio = at("(.)rho_NEDE", half_scale) / at("(.)rho_NEDE", 2 * z_decay)
        rd = float(re.search(r"comoving sound horizon rs = ([\d.]+)", log)[1])
        print(f"rho_NEDE(2 a*) / rho_NEDE(before decay) = {ratio:.8f}")
        print(f"H(0.51) = {299792.458 * at('H [1/Mpc]', 0.51):.5f} km/s/Mpc")
        print(f"D_M(0.8)/r_d = {at('comov. dist.', 0.8) / rd:.6f}")
        print(f"Source targets: z* = {p['z_decay']}, r_d = {p['rs_d']} Mpc, sigma8 = {p['sigma8']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("triggerclass", type=Path, help="built TriggerCLASS checkout at " + REVISION)
    parser.add_argument("--fixed-mass", action="store_true", help="use the rounded Table I fit without SH0ES")
    args = parser.parse_args()
    run(args.triggerclass, args.fixed_mass)
