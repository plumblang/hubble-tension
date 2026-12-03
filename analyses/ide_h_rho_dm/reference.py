#!/usr/bin/env python3
"""Check Pan et al. Table II coordinates and the Eqs. (4)–(7) background."""
import json
from math import fsum, hypot, isclose, log, log10, pi, sqrt
from pathlib import Path

C = 299792.458  # km/s
MPC_KM = 3.085677581491367e19
GYR_SECONDS = 31557600e9


def simpson(function, stop, panels=2048):
    step = stop / panels
    inner = fsum((4 if i % 2 else 2) * function(i * step) for i in range(1, panels))
    return step / 3 * (function(0) + inner + function(stop))


def main():
    witness = json.loads(Path(__file__).with_name("witness.json").read_text())
    source = {"little_h": "0.6856", "b": "0.02236", "cdm": "0.11722", "delta0": "-0.00050"}
    assert all(witness[key] == value for key, value in source.items())
    h, b, cdm, delta = map(float, source.values())
    # Blackbody mass density divided by the reference critical density.
    radiation_constant = 7.565733250033928e-16  # J m^-3 K^-4
    critical_density = 3 * (100 / MPC_KM)**2 / (8 * pi * 6.67430e-11)
    photons = radiation_constant * 2.7255**4 / ((C * 1000)**2 * critical_density)
    one_neutrino = photons * 7 / 8 * (4 / 11)**(4 / 3)
    light = photons + 2.046 * one_neutrino
    vacuum_today = h*h - b - cdm - light - hypot(one_neutrino, 0.000644)

    def cdm_density(a):
        return cdm * a**(delta - 3)

    def vacuum_density(a):
        return vacuum_today + cdm * delta / (delta - 3) * (1 - a**(delta - 3))

    def scaled_density(a):
        return (light + hypot(one_neutrino, 0.000644 * a) + b*a
                + a**4 * (cdm_density(a) + vacuum_density(a)))

    def rate(z):
        a = 1 / (1 + z)
        return 100 * sqrt(scaled_density(a)) / a**2

    assert isclose(rate(0), 68.56)
    assert abs((b + cdm + 0.000644) / h**2 - 0.2988) < 0.0006  # separately marginalized Omega_m
    assert vacuum_density(0.01) < 0 < vacuum_today
    for a in (0.01, 0.3, 0.999):
        # Integrate energy exchange in ln(a) independently of the closed form.
        integral = log(a) * simpson(lambda t: -delta * cdm_density(a**t), 1)
        assert isclose(vacuum_density(a), vacuum_today + integral, rel_tol=1e-9)
        compact = (light + hypot(one_neutrino, 0.000644 * a) + b*a + vacuum_today*a**4
                   + cdm * (3 * a**(1 + delta) - delta*a**4) / (3 - delta))
        assert isclose(scaled_density(a), compact, rel_tol=1e-14)
    assert isclose(C / rate(0), (1 + 1e-6) * C * simpson(lambda z: 1 / rate(z), 1e-6) / 1e-6,
                   rel_tol=2e-6)
    age = MPC_KM / (100 * GYR_SECONDS) * simpson(
        lambda x: 2*x**3 / sqrt(scaled_density(x*x)) if x else 0, 1)
    ordinary = (b + 0.000644) / h**2
    effective_cdm = (cdm / h**2) / (1 - delta / 3)
    omega_vacuum = 1 - ordinary - effective_cdm

    def late_rate(z):
        return 100 * h * sqrt(ordinary * (1 + z)**3
                              + effective_cdm * (1 + z)**(3 - delta) + omega_vacuum)

    # Check the declared late approximations against the radiation-inclusive
    # Eq. (7) background at the point, over the retained SN/clock redshifts.
    for z in (0, 0.05, 0.5, 1.5, 2.3):
        assert abs(late_rate(z) / rate(z) - 1) < 5e-4
    assert 13 < age < 15
    dust_age = MPC_KM / (100 * h * GYR_SECONDS) * simpson(
        lambda x: 2*x*x / sqrt(ordinary + effective_cdm*x**(2*delta) + omega_vacuum*x**6)
        if x else 0, 1)
    assert abs(dust_age - age) < 0.02
    redshift = 0.5
    dl = (1 + redshift) * C * simpson(lambda z: 1 / late_rate(z), redshift)
    magnitude = float(witness["M_B"].split()[0]) + 5 * log10(dl * 1e5)
    assert 22 < magnitude < 24
    print(f"Table II H0={rate(0):.2f}; D_L(0.5)={dl:.6f} Mpc; age={age:.6f} Gyr")


if __name__ == "__main__":
    main()
