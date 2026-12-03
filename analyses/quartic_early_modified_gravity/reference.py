"""Recompute homogeneous EMG diagnostics. See README.md for source rows and units."""
import argparse
from dataclasses import dataclass
import json
from math import pi, sqrt
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np
from scipy.constants import G, c, hbar, parsec
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize_scalar


@dataclass(frozen=True)
class Point:
    h: float
    baryons: float
    cdm: float
    mass: float  # native m_ncdm per eigenstate, eV
    field: float
    coupling: float  # xi * field**2
    alpha: float
    helium: float
    omega_m: float


# Zenodo 21277319, EMG.zip, CMB_BAO_SNe and CMB_BAO_SNe_Mb .bestfit rows.
A = Point(.6963271, .02249288, .1221721, .001031264, .3522756, .01403294, 2.530718, .2443000, .2989512)
AB = Point(.7177346, .02279548, .1308511, .003026936, .6173932, .02075358, 2.252457, .2437694, .2983124)


def coefficient(point, printed):
    value = 10 ** (2 * point.alpha)
    if printed:
        reduced_planck_mass = sqrt(hbar * c / (8 * pi * G))
        inverse_mpc = reduced_planck_mass * c / hbar * (1e6 * parsec)
        return value / 3.516e109 * inverse_mpc**2
    return value  # empirical Mpc^-2 normalization, compared against both archive peaks


def peaks(point, xi, k, start):
    # During the peak the meV neutrinos are ultrarelativistic. Densities are
    # in M_Pl^2 Mpc^-2. Keep the cosmological constant at its late flat estimate.
    H100 = 100 / (c / 1000)
    matter = 3 * H100**2 * (point.baryons + point.cdm)
    photons = 2.47298e-5  # omega_gamma at 2.7255 K
    neutrino_ratio = 3 * (7 / 8) * .71611**4 + .00441 * (7 / 8) * (4 / 11)**(4 / 3)
    radiation = 3 * H100**2 * photons * (1 + neutrino_ratio)
    vacuum = 3 * (H100 * point.h)**2 * (1 - point.omega_m)

    def quantities(x, y):
        field, velocity = y  # velocity = ds/d ln(a)
        F = 1 + xi * field**2
        gradient = 2 * xi * field
        dust = matter * np.exp(-3 * x)
        rad = radiation * np.exp(-4 * x)
        potential = k * field**4 / 4
        slope = k * field**3
        H2 = (rad + dust + potential + vacuum) / (3 * F + 3 * gradient * velocity - velocity**2 / 2)
        # Trace of Jordan-frame Einstein equation after eliminating the scalar acceleration.
        R = (dust + 4 * (potential + vacuum) + 3 * gradient * slope
             - (1 + 6 * xi) * velocity**2 * H2) / (F + 1.5 * gradient**2)
        acceleration = -(1 + R / (6 * H2)) * velocity + (gradient * R / 2 - slope) / H2
        scalar = (velocity**2 / 6 + potential / (3 * H2) - gradient * velocity) / F
        effective = (1 - (dust + rad + vacuum) / (3 * H2)) / F
        return acceleration, scalar, effective

    def derivative(x, y):
        return y[1], quantities(x, y)[0]

    solution = solve_ivp(derivative, (np.log(start), -5.), (point.field, 0.), method='DOP853',
                         rtol=1e-9, atol=1e-11, dense_output=True)
    if not solution.success:
        raise RuntimeError(solution.message)
    grid = np.linspace(-13., -5., 1801)
    values = quantities(grid, solution.sol(grid))
    result = []
    for axis in (1, 2):
        i = np.argmax(values[axis])
        if not 0 < i < len(grid) - 1:
            raise ValueError("Peak outside the search window")
        best = minimize_scalar(lambda x: -quantities(x, solution.sol(x))[axis],
                               bounds=(grid[i - 1], grid[i + 1]), method='bounded')
        result.extend((-best.fun, np.expm1(-best.x)))
    return result


def magnitude_check(std_data, point, redshifts, distances):
    get_distance = PchipInterpolator(redshifts, distances, extrapolate=False)
    for block, budget in [('pantheon_disjoint', 40), ('dovekie_split', 27)]:
        axes = json.loads((std_data / (block + '_axes.json')).read_text())['items']
        rows = json.loads((std_data / (block + '_means.json')).read_text())['rows']
        if [a['id'] for a in axes] != [r['label'] for r in rows]:
            raise ValueError(f'{block} row order mismatch')
        z = np.array([float(a['coordinate'].split('=')[1]) for a in axes])
        observed = np.array([float(r['values']['value']) for r in rows])
        cov = np.loadtxt(std_data / (block + '_cov.csv'), delimiter=',')
        weights = np.linalg.solve(cov, np.ones(len(z)))
        flat = np.array([c / (100000 * point.h) * quad(
            lambda y: 1 / sqrt(1 + point.omega_m * ((1 + y)**3 - 1)), 0, zi)[0] for zi in z])
        for name, dm in [('flat', flat), ('hi_class', get_distance(z))]:
            residual = observed - 25 - 5 * np.log10((1 + z) * dm)
            offset = weights @ residual / weights.sum()
            difference = residual - offset
            chi2 = difference @ np.linalg.solve(cov, difference)
            msg = f'{block} {name}: offset={offset:.6f}, chi2={chi2:.6f}'
            if chi2 < budget:
                span = sqrt((budget - chi2) / weights.sum())
                msg += f', allowed=[{offset - span:.6f},{offset + span:.6f}]'
            print(msg)
        print('max |delta mu| at these bins [mag]',
              np.max(np.abs(5 * np.log10(get_distance(z) / flat))))


def hiclass(binary, point, xi, k, std_data=None, *, check_stability=False):
    # Dedicated patched checkout, using background and thermodynamics only.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        params = {
            'gravity_model': 'quartic_emg', 'parameters_smg': f'{xi},{k},1e-8,{point.field},0.7',
            'Omega_Lambda': 0, 'Omega_fld': 0, 'Omega_smg': -1, 'h': point.h,
            'omega_b': point.baryons, 'omega_cdm': point.cdm, 'm_ncdm': point.mass,
            'N_ncdm': 1, 'deg_ncdm': 3, 'N_ur': .00441, 'T_ncdm': .71611,
            'YHe': point.helium, 'recombination': 'HyRec', 'a_ini_over_a_today_default': 1e-9,
            'a_ini_test_qs_smg': 1e-9, 'pert_ic_ini_z_ref_smg': 1e8, 'a_min_stability_test_smg': 1e-6,
            'skip_stability_tests_smg': 'no' if check_stability else 'yes',
            'write background': 'yes', 'output_background_smg': 10, 'background_verbose': 1,
            'thermodynamics_verbose': 1, 'root': str(root / 'reference_'),
        }
        ini = root / 'point.ini'
        ini.write_text(''.join(f'{key} = {value}\n' for key, value in params.items()))
        run = subprocess.run([binary, str(ini)], cwd=binary.parent, capture_output=True, text=True)
        if run.returncode:
            raise RuntimeError(run.stdout + run.stderr)
        log = run.stdout
        for line in log.splitlines():
            if any(word in line for word in ('age =', 'sound horizon', '100*theta', 'z_rec', 'z_d =')):
                print(line.strip())
        table, = root.glob('*background.dat')
        with table.open() as f:
            header = next(line for line in f if re.match(r'^#\s+1:z\s', line))
        columns = {name.strip(): int(i) - 1 for i, name in re.findall(r'(\d+):(.+?)(?=\s+\d+:|$)', header)}
        data = np.loadtxt(table)[::-1]
        z = data[:, columns['z']]
        rate = (c / 1000) * np.interp(.51, z, data[:, columns['H [1/Mpc]']])
        print(f'H(0.51) = {rate:.6f} km/s/Mpc')
        local_field = data[z < 2., columns['phi_smg']]
        print(f'max xi*s^2 on tabulated 0 <= z < 2: {np.max(xi * local_field**2):.8g}')
        if std_data:
            magnitude_check(std_data, point, z, data[:, columns['comov. dist.']])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hiclass', type=Path, help='Binary built with the accompanying patch')
    parser.add_argument('--std-data', type=Path, help='Optional Plumb std/data for the fixed-point SN check')
    parser.add_argument('--check-stability', action='store_true',
                        help='Require hi_class to pass its scalar and tensor stability tests')
    args = parser.parse_args()
    if args.std_data and not args.hiclass:
        parser.error('--std-data requires --hiclass')
    if args.check_stability and not args.hiclass:
        parser.error('--check-stability requires --hiclass')
    for label, point, minimal, printed in [
        ('A', A, False, False), ('A minimal', A, True, False),
        ('A printed', A, False, True), ('A+B', AB, False, False),
    ]:
        xi = 0. if minimal else point.coupling / point.field**2
        k = coefficient(point, printed)
        print(f'{label}  xi={xi:.9g}  quartic={k:.9g} Mpc^-2', flush=True)
        for start in (1e-8, 1e-9):
            values = peaks(point, xi, k, start)
            print(f'  a_ini={start:g}, scalar fraction & z, effective fraction & z:',
                  *(f'{v:.8g}' for v in values), flush=True)
        if args.hiclass and not printed:
            hiclass(args.hiclass.resolve(), point, xi, k, args.std_data if label == 'A' else None,
                    check_stability=args.check_stability)
