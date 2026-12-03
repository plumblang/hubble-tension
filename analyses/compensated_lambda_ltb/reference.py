"""Reconstruct Camarena et al. Eq. (21) and optionally compare monteLLTB/vd2020."""
import argparse
import hashlib
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.constants import parsec
from scipy.integrate import quad, solve_ivp
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq, minimize_scalar

C = 299792.458  # km/s
H0, OM, DELTA_L, R_L = 68.4, 0.302, -0.013, 294.0  # Eq. (21), km/s/Mpc and Mpc


def window(x):
    if x <= 0:
        return 1.0, 0.0
    if x >= 1:
        return 0.0, 0.0
    g = (1 - x)**3 / x
    return -math.expm1(-g), -math.exp(-g) * (1 - x)**2 * (1 + 2*x) / x**2


def speed(a, k):
    return math.sqrt(OM / a + k + (1 - OM) * a**2)


def integral(f, a, b):
    return quad(f, a, b, epsabs=2e-12, epsrel=2e-12)[0]


def age(a, k):
    return integral(lambda u: 2*u**2 / math.sqrt(OM + k*u**2 + (1 - OM)*u**6), 0, math.sqrt(a))


def scale_at_age(t, k):
    return brentq(lambda a: age(a, k) - t, 0.001, 2, xtol=1e-13)


def scale_curvature_derivative(a, k):
    return 0.5 * speed(a, k) * integral(lambda u: speed(u, k)**-3, 0, a)


class LightCone:
    def __init__(self):
        self.t0 = age(1, 0)
        a_l = (1 + DELTA_L)**(-1/3)
        k_l = brentq(lambda k: age(a_l, k) - self.t0, 0, 0.5)
        da = scale_curvature_derivative(a_l, k_l)

        # Local density equals the exterior density at r_L, i.e. a^2 R' = 1.
        def crossing(x):
            w, dw = window(x)
            return a_l**2 * (a_l + x * da * k_l * dw / w) - 1

        x_l = brentq(crossing, 0.01, 0.97)
        self.k = k_l / window(x_l)[0]
        self.rb = R_L / (x_l * a_l)  # comoving Mpc in the mass gauge
        self.ac = scale_at_age(self.t0, self.k)
        self.delta0 = self.ac**-3 - 1

        def rhs(z, tr):
            t, r = tr
            _, _, radial, radial_dot, k = self.shell(t, r)
            return (-radial / ((1+z) * radial_dot),
                    math.sqrt(1+k*r*r) / ((1+z) * radial_dot))

        def boundary(z, tr):
            return tr[1] - self.rb * H0 / C

        boundary.terminal = True
        self.solution = solve_ivp(rhs, (0, 0.7), (self.t0, 0), events=boundary,
                                  rtol=3e-11, atol=1e-13, dense_output=True)
        self.zb, = self.solution.t_events[0]
        t_b, _ = self.solution.y_events[0][0]
        self.match = scale_at_age(t_b, 0) * (1+self.zb)

    def shell(self, t, r):
        x = r * C / (H0 * self.rb)
        w, dw = window(x)
        k = self.k * w
        a = scale_at_age(t, k)
        v = speed(a, k)
        da = scale_curvature_derivative(a, k)
        slope = self.k * x * dw
        radial = a + slope * da
        radial_dot = v + slope * (1 + (2*(1-OM)*a - OM/a**2)*da) / (2*v)
        return a, v, radial, radial_dot, k

    def outflow_today(self, radius):
        """Areal expansion excess on today's common proper-time slice."""
        a, v, _, _, _ = self.shell(self.t0, radius * H0 / C)
        return H0 * radius * (v - a)

    def point(self, z):
        if z < self.zb:
            t, r = self.solution.sol(z)
            a, v, radial, radial_dot, _ = self.shell(t, r)
            return (1+z)**2 * a*r*C/H0, H0*radial_dot/radial, H0*v/a

        def rate(u):
            return H0 * math.sqrt(OM*((1+u)/self.match)**3 + 1-OM)

        distance = (1+z)*(self.match*self.rb + C*integral(lambda u: 1/rate(u), self.zb, z))
        return distance, rate(z), rate(z)


def profile_offset(observed, model, precision):
    residual = observed - model
    offset = np.sum(precision @ residual) / np.sum(precision)
    centered = residual - offset
    return float(offset), float(centered @ precision @ centered)


def supernovae(ray, cache):
    # Apply the released study projections twice on the same frame and rows.
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
    import project_dovekie as des
    import project_pantheon as pp

    def verify(path, digest):
        with path.open('rb') as stream:
            if hashlib.file_digest(stream, 'sha256').hexdigest() != digest:
                raise ValueError(f'Input hash mismatch for {path}')

    pdir, ddir = cache / 'upstream', cache / 'dovekie'
    for _, name, pin in pp.SOURCES[:2]:
        verify(pdir / name, pin)
    for name, pin in des.DOVEKIE_FILES[:2]:
        verify(ddir / name, pin)

    def moduli(zhd, zhel):
        # The ray uses VPEC-corrected CMB-frame redshift. The flux factor
        # uses the measured heliocentric redshift, as in the release fits.
        dl = np.array([ray.point(z)[0] for z in zhd])
        return 25 + 5*np.log10(dl * (1+zhel) / (1+zhd))

    records = pp.load_table(pdir / 'Pantheon+SH0ES.dat')
    exclude = {row['CID'] for row in records if int(row['IS_CALIBRATOR']) or int(row['USED_IN_SH0ES_HF'])}
    select = np.array([row['CID'] not in exclude and float(row['zHD']) > .01 for row in records])
    if select.sum() != 1298:
        raise ValueError('Unexpected number of SH0ES-excised Pantheon+ rows')
    def selected(name):
        return np.array([float(row[name]) for row in records])[select]
    z, hel, observed = map(selected, ['zHD', 'zHEL', 'm_b_corr'])
    zcmb, vpec = map(selected, ['zCMB', 'VPEC'])
    vpec_residual = np.max(np.abs(C * ((1 + zcmb) / (1 + z) - 1) - vpec))
    if vpec_residual > 3:
        raise ValueError('Pantheon+ redshift/VPEC relation disagrees at catalog precision')
    print(f'Pantheon+ catalog VPEC conversion residual: at most {vpec_residual:.3f} km/s')
    cov = pp.load_cov(pdir / 'Pantheon+SH0ES_STAT+SYS.cov')[0][np.ix_(select, select)]
    event_mu = moduli(z, hel)
    zb, yb, pb, _, weight, *_ = pp.compress_subset(z, hel, observed, event_mu, cov)
    magnitude, chi2 = profile_offset(yb, pb, weight)
    half_width = math.sqrt((40-chi2)/weight.sum())
    print(f'Pantheon+ projected M_B={magnitude:.6f} chi2={chi2:.6f} '
          f'budget-40 M_B=[{magnitude-half_width:.6f},{magnitude+half_width:.6f}]')
    print('Pantheon+ bin-centre:', profile_offset(yb, moduli(zb, zb), weight))
    flat = pp.mu_model(z, hel, OM, -1, 0, H0)
    _, _, pf, *_ = pp.compress_subset(z, hel, observed, flat, cov)
    print('Pantheon+ homogeneous exterior projected:', profile_offset(yb, pf, weight))
    chol = cho_factor(cov)
    def full_pp(model):
        residual = observed - model
        offset = cho_solve(chol, residual).sum() / cho_solve(chol, np.ones_like(z)).sum()
        residual -= offset
        return residual @ cho_solve(chol, residual)
    print(f'Pantheon+ full-covariance change in chi2: {full_pp(event_mu)-full_pp(flat):.6f}')

    ids, z, hel, observed, _, weight = des.load_dovekie(ddir)
    zb, yb, _, precision, *_ = des.build_split_bins(ids, z, hel, observed, weight)
    event_mu = moduli(z, hel)
    _, pb, *_ = des.build_split_bins(ids, z, hel, event_mu, weight)
    print('Dovekie projected (offset, chi2), bin-centre (offset, chi2):',
          profile_offset(yb, pb, precision), profile_offset(yb, moduli(zb, zb), precision))
    flat = des.mu_model(z, hel, OM, -1, 0, H0)
    _, pf, *_ = des.build_split_bins(ids, z, hel, flat, weight)
    print('Dovekie homogeneous exterior projected:', profile_offset(yb, pf, precision))
    print(f'Dovekie full-precision change in chi2: '
          f'{profile_offset(observed, event_mu, weight)[1]-profile_offset(observed, flat, weight)[1]:.6f}')


def inner_approximation_error(ray):
    chi = lambda z: integral(lambda u: 1 / math.sqrt(OM*(1+u)**3 + 1-OM), 0, z)
    chi_b = chi(ray.zb)
    boundary_ratio = ray.match * ray.rb * H0 / (C * chi_b)
    central_rate = speed(ray.ac, ray.k) / ray.ac
    errors = []
    for z in np.linspace(0.0001, ray.zb, 201):
        w, _ = window(chi(z)/chi_b)
        dl = (1+z)*C/H0*chi(z) * (1/(1+(central_rate-1)*w) + (boundary_ratio-1)*(1-w))
        errors.append(abs(5*math.log10(dl/ray.point(z)[0])))
    return max(errors)


def original(ray, binary):
    # The split is the archived omega_b starting value and the Eq. (21) total dust density.
    # z_drag is required for the output ruler columns, unused in the late light cone.
    args = ['b', H0, 0.022253, OM*(H0/100)**2 - 0.022253, 0, 1-OM, -1,
            ray.delta0, ray.zb, 1060]
    result = subprocess.run([str(binary.resolve()), *map(str, args)], check=True,
                            capture_output=True, text=True, timeout=120)
    lines = result.stdout.splitlines()
    start = next(i for i, line in enumerate(lines) if line.split()[:4] == ['z', 't', 'r', 'd_A'])
    count = int(lines[-1])
    table = np.genfromtxt(lines[start:start+count+1], names=True)
    def read(z, key):
        return np.interp(z, table['z'], table[key])
    for z in [0.05, 0.51]:
        right = np.searchsorted(table['z'], z)
        nodes = table['z'][right-1:right+1]
        knot_residual = max(abs(ray.point(u)[0] - (1+u)**2*read(u,'d_A')) for u in nodes)
        print(f'bracketing z={nodes[0]:.6f},{nodes[1]:.6f}: max DL knot difference {knot_residual:.6f} Mpc')
        print(f'vd2020 z={z} DL={(1+z)**2*read(z,"d_A"):.5f} '
              f'H_parallel={read(z,"HL"):.5f} H_perp={read(z,"H"):.5f}')
    # The released likelihood evaluates its enclosed contrast with R0_r(rL) as
    # an argument to a function interpolated on mass-gauge r. Report both conventions.
    x_l = float(next(ln.split()[-1] for ln in lines if 'r/L at which delta density changes sign' in ln))
    rb_mpc = float(next(ln.split()[-1] for ln in lines if 'Furthest border:' in ln))
    rb = read(ray.zb, 'r')
    rl = x_l * rb
    areal_l = np.interp(rl, table['r'], table['R0_r'])
    def contrast(r):
        return (np.interp(rb, table['r'], table['a0_r']) /
                np.interp(r, table['r'], table['a0_r']))**3 - 1
    print(f'vd2020 r_B={rb_mpc:.5f} r_L_out={areal_l*rb_mpc/rb:.5f} '
          f'delta_L(r_L)={contrast(rl):.7f} released_coordinate={contrast(areal_l):.7f}')

    src = binary.resolve().parents[3] / 'montepython_files'
    sys.path.insert(0, str(src / 'montepython'))
    from LLTB_functions import derivate_functions
    functions = derivate_functions(table, {'zB': ray.zb, 'VH0': H0, 'VOmegaDE': 1-OM,
                                           'VOmegaK': 0, 'MB': 0})
    data = src / 'data' / 'Pantheon-low'
    zsn, dmb = np.loadtxt(data / 'low-sne.txt', usecols=(1, 5), unpack=True)
    entries = np.loadtxt(data / 'cov_low-sne.dat')
    if entries[0] != len(zsn) or len(zsn) != 237:
        raise ValueError('Unexpected Pantheon low-z covariance')
    covariance = entries[1:].reshape((len(zsn), len(zsn))) + np.diag(dmb**2)
    factor = cho_factor(covariance)
    target_mu = functions.muz_LLTB(zsn)
    def fit(prediction):
        def chi(h):
            delta = prediction(h) - target_mu
            return delta @ cho_solve(factor, delta)
        return minimize_scalar(chi, bounds=(50, 100), method='bounded').x
    h_local = fit(lambda h: functions.mu_cosmo_LLTB(zsn, h))
    h_fixed = fit(lambda h: functions.mu_cosmo_FLRW(zsn, h, -0.55))
    print(f'vd2020 237-supernova mock fits: H0_L={h_local:.6f} H0_R={h_fixed:.6f} km/s/Mpc')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vd2020', type=Path)
    parser.add_argument('--sn-cache', type=Path, help='study cache containing upstream/ and dovekie/')
    args = parser.parse_args()
    ray = LightCone()
    print(f'delta0={ray.delta0:.10f} k={ray.k:.10f} r_B={ray.rb:.9f} Mpc '
          f'z_B={ray.zb:.10f} (1+z_B)a_B={ray.match:.12f}')
    for z in [0.0, 0.05, 0.51]:
        dl, hp, ht = ray.point(z)
        print(f'z={z} DL={dl:.5f} Mpc H_parallel={hp:.5f} H_perp={ht:.5f} km/s/Mpc')
    np.testing.assert_allclose(ray.point(.05), (226.450, 69.814, 70.323), atol=.001, rtol=0)
    np.testing.assert_allclose(ray.point(.51), (2966.787, 90.168, 90.168), atol=.001, rtol=0)
    age_gyr = ray.t0 / H0 * (1e3 * parsec) / (365.25 * 86400 * 1e9)
    print(f'Common age {age_gyr:.5f} Gyr')
    core_radius = R_L * (1 + DELTA_L)**(1/3)
    print(f'Areal outflow today at the core edge: {ray.outflow_today(core_radius):.5f} km/s')
    np.testing.assert_allclose(ray.outflow_today(ray.rb), 0, atol=1e-7)
    print(f'Largest inner-distance residual on 201 redshifts: {inner_approximation_error(ray):.7f} mag')
    if args.sn_cache:
        supernovae(ray, args.sn_cache)
    if args.vd2020:
        original(ray, args.vd2020)
