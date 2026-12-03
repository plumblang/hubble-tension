"""Reproduce crowding sensitivities for the JWST, Pantheon+, R22 and paired-host data."""

import argparse
import hashlib
import json
from math import log10
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, solve_triangular
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from fetch_upstream import FILES, fetch
from project_pantheon import BIN_EDGES, load_cov, load_table

# Riess et al. 2024, arXiv:2401.04773v1, Section 3.2 and Figure 8.
ANCHOR = 29.397
CLAIM = 5 * log10(73 / 67.5) / (31.7 - ANCHOR)


def jwst_comparison():
    # Table 3 in its printed order: N5584, N5643, N1559, N5468, N1448.
    jwst = np.array([31.838, 30.520, 31.371, 32.975, 31.289]) - ANCHOR
    hst = np.array([31.828, 30.518, 31.473, 33.058, 31.236]) - ANCHOR
    jwst_sigma = np.array([.011, .011, .015, .019, .017])
    hst_sigma = np.array([.032, .028, .041, .049, .029])
    total_sigma = np.array([.042, .039, .050, .058, .042])
    # Each instrument's anchor PL intercept is shared by all host distances.
    # Equation (2) cancels the common geometric distance in these contrasts.
    jwst_cov = np.diag(jwst_sigma**2) + .017**2
    hst_cov = np.diag(hst_sigma**2) + .017**2
    delta = jwst - hst
    np.testing.assert_allclose(delta, [.010, .002, -.102, -.083, .053], atol=1e-12)
    np.testing.assert_allclose(np.sqrt(np.diag(jwst_cov + hst_cov)), total_sigma, atol=.001)

    # Table 4 mean check using Table 3's printed row weights, with common-mode
    # errors retained in the uncertainty on their weighted sum.
    weights = 1 / total_sigma**2
    weights /= weights.sum()
    np.testing.assert_allclose(weights @ delta, -.011, atol=.0005)
    print('Table 3 published-error weighted mean and propagated SE [mag]:',
          weights @ delta, np.sqrt(weights @ (jwst_cov + hst_cov) @ weights))

    # Figure 8's abscissa is measured with JWST. Profile the five true
    # anchor-relative distances for the positive-distance ramp. Under two
    # independent Gaussian intercept series this leaves hst - (1-beta)*jwst.
    def chi2(beta):
        residual = hst - (1 - beta) * jwst
        cov = hst_cov + (1 - beta)**2 * jwst_cov
        return residual @ np.linalg.solve(cov, residual)

    best = minimize_scalar(chi2, bounds=(-.2, .2), method='bounded', options={'xatol': 1e-12})
    if not best.success:
        raise RuntimeError(best.message)
    print('Latent-distance profile, unrestricted best slope / chi2:', best.x, best.fun)
    for beta in (0, .07, CLAIM):
        print('slope, bias at 31.7 [mag], chi2, delta chi2 from best:',
              beta, beta * (31.7 - ANCHOR), chi2(beta), chi2(beta) - best.fun)
    # N5468 (Table 3). The two reported modulus errors already contain
    # their anchor intercepts. The triangle inequality allows either sign
    # of their cross-instrument covariance.
    contrast = hst[3] - (1 - CLAIM) * jwst[3]
    max_sigma = .052 + abs(1 - CLAIM) * .026
    print('NGC 5468 residual [mag], maximum SD [mag], minimum |residual|/SD:',
          contrast, max_sigma, abs(contrast) / max_sigma)


def r22_response(cache):
    from astropy.io import fits

    # R22 arXiv:2112.04510, Section 2.1, design matrix and Eq. (6).
    cache.mkdir(parents=True, exist_ok=True)
    data = []
    for host, path, digest in FILES:
        if path.endswith('.fits'):
            fetch(cache, host, path, digest)
            data.append(fits.getdata(cache / Path(path).name).astype(float))
    y, design, cov = data
    design = design.T
    assert (y.shape, design.shape, cov.shape) == ((3492,), (3492, 47), (3492, 3492))
    lower = cholesky(cov, lower=True)
    whitened = solve_triangular(lower, design, lower=True)
    q, r = np.linalg.qr(whitened)

    def project(values):
        white = solve_triangular(lower, values, lower=True)
        return solve_triangular(r, q.T @ white)

    center = project(y)
    # First 37 columns identify SN hosts; column 38 is the Cepheid intercept.
    # Their intersection picks HST Cepheids, excluding the SNe in those hosts.
    hosts = design[:, :37]
    cepheids = design[:, 38] == 1
    assert np.count_nonzero(cepheids & (hosts.sum(axis=1) == 1)) == 2150
    assert np.all(hosts[cepheids].sum(axis=1) <= 1)
    anchor = ANCHOR + center[37]  # R22 Eq. (2), fitted geometric offset.
    relative = np.maximum(center[:37] - anchor, 0)
    add_to_hst = cepheids * (hosts @ relative)
    shift = project(add_to_hst)
    assert np.count_nonzero(add_to_hst) == 1891
    np.testing.assert_allclose([center[42], 10**(center[46] / 5)], [-19.253, 73.04], atol=.005)
    np.testing.assert_allclose(-shift[42], 2.5717935748, rtol=0, atol=1e-10)
    np.testing.assert_allclose(project(y + CLAIM * add_to_hst) - center, CLAIM * shift, atol=1e-12)
    print('Baseline R22 M_B [mag], H0 [km/s/Mpc], fitted anchor [mag]:',
          center[42], 10**(center[46] / 5), anchor)
    print('Published-minus-corrected M_B response per unit slope [mag]:', -shift[42])
    print('Fixed-design corrected M_B, H0 at benchmark:',
          center[42] + CLAIM * shift[42], 10**((center[46] + CLAIM * shift[46]) / 5))

    # The anchor parameter in the FITS is mu_a - ANCHOR. In affected
    # Cepheid equations use (1-beta)*mu_h + beta*mu_a. Keep all SN rows.
    affected_hosts = relative > 0
    distant = cepheids & ((hosts @ affected_hosts) == 1)
    derivative = np.zeros_like(design)
    derivative[distant, :37] = -hosts[distant]
    derivative[distant, 37] = 1
    response = solve_triangular(lower, y, lower=True)
    white_derivative = solve_triangular(lower, derivative, lower=True)
    response_derivative = solve_triangular(lower, -ANCHOR * distant, lower=True)
    host_relative = np.eye(47)[:37]
    host_relative[:, 37] = -1

    # Bound the covariance between neighboring fits using Weyl's inequality
    # in QR coordinates. The same bound validates the fixed host branches.
    slopes = np.linspace(0, CLAIM, 17)
    radius = slopes[1] / 2
    variance_ranges = []
    fits_by_slope = {}
    for beta in slopes:
        matrix = whitened + beta * white_derivative
        observed = response + beta * response_derivative
        basis, upper = np.linalg.qr(matrix)
        fitted = solve_triangular(upper, basis.T @ observed)
        inverse = solve_triangular(upper, np.eye(47))
        parameter_cov = inverse @ inverse.T
        variance = parameter_cov[42, 42]
        perturbation = white_derivative @ inverse
        epsilon = radius * np.linalg.norm(perturbation, ord=2)
        assert epsilon < 1
        variance_ranges.append((variance / (1 + epsilon)**2, variance / (1 - epsilon)**2))

        residual = observed - matrix @ fitted
        residual_slope = response_derivative - white_derivative @ fitted
        displacement = radius * (
            np.linalg.norm(perturbation.T @ residual) / (1 - epsilon)**2
            + np.linalg.norm(residual_slope) / (1 - epsilon))
        gap = host_relative @ fitted - ANCHOR
        assert np.all(np.abs(gap) > displacement * np.linalg.norm(host_relative @ inverse, axis=1))
        np.testing.assert_array_equal(gap > 0, affected_hosts)
        if beta in (0, CLAIM / 2, CLAIM):
            # Independent covariance check in column-scaled SVD coordinates.
            scales = np.linalg.norm(matrix, axis=0)
            u, singular, vh = np.linalg.svd(matrix / scales, full_matrices=False)
            pullback = (vh.T / scales[:, None]) / singular
            np.testing.assert_allclose(parameter_cov, pullback @ pullback.T, atol=2e-14)
            np.testing.assert_allclose(fitted, pullback @ (u.T @ observed), atol=1e-11)
            fits_by_slope[beta] = parameter_cov
            print("Full R22 slope, M_B, H0, Var(M_B), host variance range, anchor variance,"
                  " host-anchor covariance range:", beta, fitted[42], 10**(fitted[46] / 5), variance,
                  np.diag(parameter_cov)[:37].min(), np.diag(parameter_cov)[:37].max(),
                  parameter_cov[37, 37], parameter_cov[:37, 37].min(), parameter_cov[:37, 37].max())

    low = min(a for a, _ in variance_ranges)
    high = max(b for _, b in variance_ranges)
    print("Full R22 Var(M_B) envelope on the slope interval [mag^2]:", low, high)
    print("Full R22 max absolute host covariance shift at benchmark [mag^2]:",
          np.max(np.abs(fits_by_slope[CLAIM][:37, :37] - fits_by_slope[0][:37, :37])))

    # R22 Table 6 column b drops every SN. Here the whole host/anchor fit
    # is a coordinate transformation, because there are no SN equations.
    keep = design[:, 42] == 0
    ceph_design = np.delete(design[keep], [42, 46], axis=1)
    ceph_lower = cholesky(cov[np.ix_(keep, keep)], lower=True)
    ceph_q, ceph_r = np.linalg.qr(solve_triangular(ceph_lower, ceph_design, lower=True))
    ceph_y = solve_triangular(ceph_lower, y[keep], lower=True)
    ceph_center = solve_triangular(ceph_r, ceph_q.T @ ceph_y)
    ceph_center[37] += ANCHOR
    ceph_inverse = solve_triangular(ceph_r, np.eye(len(ceph_r)))
    ceph_cov = ceph_inverse[:38] @ ceph_inverse[:38].T
    ceph_gaps = ceph_center[:37] - ceph_center[37]
    np.testing.assert_array_equal(ceph_gaps > 0, affected_hosts)
    ramp = host_relative[:, :38] * affected_hosts[:, None]
    transform = np.eye(38)
    transform[:37] += CLAIM / (1 - CLAIM) * ramp
    benchmark_cov = transform @ ceph_cov @ transform.T
    ceph_altered = ceph_design + CLAIM * np.delete(derivative[keep], [42, 46], axis=1)
    ceph_observed = y[keep] - CLAIM * ANCHOR * distant[keep]
    a_q, a_r = np.linalg.qr(solve_triangular(ceph_lower, ceph_altered, lower=True))
    again = solve_triangular(a_r, a_q.T @ solve_triangular(ceph_lower, ceph_observed, lower=True))[:38]
    again[37] += ANCHOR
    inverse = solve_triangular(a_r, np.eye(len(a_r)))
    np.testing.assert_allclose(again, transform @ ceph_center[:38], atol=2e-12)
    np.testing.assert_allclose(inverse[:38] @ inverse[:38].T, benchmark_cov, atol=2e-14)
    print("R22 no-SN host-anchor variance at zero and benchmark [mag^2]:", ceph_cov[37, 37],
          benchmark_cov[37, 37])
    print("R22 no-SN max absolute host covariance shift at benchmark [mag^2]:",
          np.max(np.abs(benchmark_cov[:37, :37] - ceph_cov[:37, :37])))
    print("Nominal R22 full versus no-SN max absolute host covariance difference [mag^2]:",
          np.max(np.abs(fits_by_slope[0][:37, :37] - ceph_cov[:37, :37])))
    calibrator_rows = design[3130:3207]
    np.testing.assert_array_equal(calibrator_rows[:, 42], 1)
    np.testing.assert_array_equal(calibrator_rows[:, :37].sum(axis=1), 1)
    # These are R22's own flow rows, distinct from the retained Pantheon+ sample.
    internal_cross = cov[3130:3207, 3215:]
    print("Raw R22 calibrator-to-own-flow cross entries, maximum magnitude [mag^2]:",
          np.count_nonzero(internal_cross), np.max(np.abs(internal_cross)))
    r22_flow = design[3215:]  # Unchanged rows, so Cov(p_hat, y_flow) = C_p X_flow^T.
    baseline_cross = r22_flow @ fits_by_slope[0][:, 42]
    refit_cross = r22_flow @ fits_by_slope[CLAIM][:, 42]
    print("R22 M_B-to-own-flow largest |cross covariance|, zero/benchmark, max shift [mag^2]:",
          np.max(np.abs(baseline_cross)), np.max(np.abs(refit_cross)),
          np.max(np.abs(refit_cross - baseline_cross)))
    return ceph_center[:38], ceph_cov, calibrator_rows[:, :37].sum(axis=0)


def pantheon_response(cache, ceph_center, ceph_cov, r22_cal_counts):
    for host, path, digest in FILES:
        if path.endswith(('SH0ES.dat', 'STAT+SYS.cov', 'STATONLY.cov')):
            fetch(cache, host, path, digest)
    rows = load_table(cache / 'Pantheon+SH0ES.dat')
    cov, _ = load_cov(cache / 'Pantheon+SH0ES_STAT+SYS.cov')
    cal = np.array([int(row['IS_CALIBRATOR']) == 1 for row in rows])
    flow = np.array([int(row['USED_IN_SH0ES_HF']) == 1 for row in rows])
    cid = np.array([row['CID'] for row in rows])
    z = np.array([float(row['zHD']) for row in rows])
    retained = ~np.isin(cid, cid[cal | flow]) & (z > .01)
    host_distances = np.array([float(row['CEPH_DIST']) for row in rows])[cal]
    mb = np.array([float(row['m_b_corr']) for row in rows])[cal] - host_distances
    assert (len(host_distances), len(np.unique(host_distances)), retained.sum()) == (77, 37, 1298)
    assert set(cid[cal][host_distances <= ANCHOR]) == {'2011fe'}
    # Match numerical distance ordering for a cross-release sensitivity only.
    # Counts and an unambiguous nearest match verify the proposed row mapping.
    unique, indices = np.unique(host_distances, return_inverse=True)
    order = np.argsort(ceph_center[:37])
    difference = ceph_center[order] - unique
    nearest = np.argmin(np.abs(unique[:, None] - ceph_center[:37]), axis=1)
    np.testing.assert_array_equal(nearest, order)
    mapping = np.eye(37)[order[indices]]
    np.testing.assert_array_equal(mapping.sum(axis=0), r22_cal_counts)
    ceph_anchor = ceph_center[37]
    print('R22 no-SN anchor; range of sorted R22 minus Pantheon+ host moduli:',
          ceph_anchor, difference.min(), difference.max())

    ccal = cov[np.ix_(cal, cal)]
    weights = cho_solve(cho_factor(ccal), np.ones(len(host_distances)))
    weights /= weights.sum()
    print('Pantheon+ calibrator M_B, SE [mag]:', weights @ mb, np.sqrt(weights @ ccal @ weights))
    for anchor in (ANCHOR, ceph_anchor):
        relative = np.maximum(host_distances - anchor, 0)
        response = weights @ relative
        if anchor == ANCHOR:
            np.testing.assert_allclose(response, 2.6510183950, atol=1e-10, rtol=0)
        print('Pivot, unit-slope response, full-ramp fixed-template shift, corrected M_B:',
              anchor, response, CLAIM * response, weights @ (mb - CLAIM * relative))
        # Holding the measured host coordinate and the pivot at their central
        # values, invert mu_pub = mu_true - beta*(mu_true - pivot) above pivot.
        print('Latent central-value correction only, corrected M_B:',
              weights @ (mb - CLAIM / (1 - CLAIM) * relative))

    # A fixed deterministic shift changes the calibrator mean. Its joint
    # covariance with the redshift bins uses the original release response.
    bins = np.searchsorted(BIN_EDGES, z[retained], side='right') - 1
    assert np.all((0 <= bins) & (bins < len(BIN_EDGES) - 1))
    indicators = np.eye(len(BIN_EDGES) - 1)[bins]
    metric = cho_factor(cov[np.ix_(retained, retained)])
    precision_columns = cho_solve(metric, indicators)
    bin_cov = cho_solve(cho_factor(indicators.T @ precision_columns), np.eye(indicators.shape[1]))
    cross_rows = cov[np.ix_(cal, retained)]
    bin_weights = precision_columns @ bin_cov
    integrated_cross = cross_rows @ bin_weights
    nominal_cross = weights @ integrated_cross
    joint = np.block([[np.array([[weights @ ccal @ weights]]), nominal_cross[None, :]],
                      [nominal_cross[:, None], bin_cov]])
    cholesky(joint)
    print('Nominal fixed-template calibrator-to-20-bin covariance [mag^2]:', nominal_cross.tolist())
    stat, _ = load_cov(cache / 'Pantheon+SH0ES_STATONLY.cov')
    np.testing.assert_array_equal(stat[np.ix_(cal, retained)], 0)
    assert np.count_nonzero(cross_rows) == 99_945
    extra_diagonal = np.diag(ccal - stat[np.ix_(cal, cal)])
    assert extra_diagonal.min() < 0
    print('STAT+SYS cal-to-retained max absolute row cov, minimum (STAT+SYS - STATONLY) cal diagonal:',
          np.max(np.abs(cross_rows)), extra_diagonal.min())

    # C_beta = C_0 - t*(K + K.T) + t^2*S; L_beta = L_0 - t*T,
    # with t = beta/(1-beta), K = Cov(m_b - H mu, d), S = Cov(d), T = Cov(d, m_ret).
    # Conditional proxy: replace only the additive Cepheid contribution of
    # Brout Eq. (15) using the November R22 no-SN covariance on (mu, mu_a).
    host = np.column_stack((mapping, np.zeros(len(mapping))))
    active = host_distances > ceph_anchor
    ramp = np.column_stack((mapping, -np.ones(len(mapping)))) * active[:, None]
    host_cov = host @ ceph_cov @ host.T
    host_ramp_cov = host @ ceph_cov @ ramp.T
    ramp_cov = ramp @ ceph_cov @ ramp.T
    nominal_var = weights @ ccal @ weights
    print('R22 proxy host covariance lifted to Pantheon+, range of diagonal [mag^2]:',
          np.diag(host_cov).min(), np.diag(host_cov).max())
    # Check that the hypothetical SN-only remainder is a valid joint covariance.
    cholesky(ccal - host_cov - cross_rows @ cho_solve(metric, cross_rows.T))
    ramp_variance = weights @ ramp_cov @ weights
    host_ramp = weights @ host_ramp_cov @ weights
    print('R22 proxy nominal-weight host variance, host-ramp covariance, ramp variance [mag^2]:',
          weights @ host_cov @ weights, host_ramp, ramp_variance)
    print('R22 proxy nominal-weight Cov(affected host, anchor), anchor variance contribution [mag^2]:',
          (weights @ (mapping * active[:, None])) @ ceph_cov[:37, 37],
          (weights @ active)**2 * ceph_cov[37, 37])

    relative = np.maximum(host_distances - ceph_anchor, 0)
    for beta in (0, CLAIM / 2, CLAIM):
        t = beta / (1 - beta)
        shifted_cal = ccal + t * (host_ramp_cov + host_ramp_cov.T) + t**2 * ramp_cov
        host_jacobian = host + t * ramp
        np.testing.assert_allclose(shifted_cal - ccal,
                                   host_jacobian @ ceph_cov @ host_jacobian.T - host_cov,
                                   atol=2e-17)
        new_weights = cho_solve(cho_factor(shifted_cal), np.ones(len(weights)))
        new_weights /= new_weights.sum()
        projected_var = new_weights @ shifted_cal @ new_weights
        projected_cross = new_weights @ integrated_cross
        cholesky(np.block([[np.array([[projected_var]]), projected_cross[None, :]],
                           [projected_cross[:, None], bin_cov]]))
        # Marginal bounds for the *nominal* calibrator weights. These allow
        # unknown signed correlations, conditional only on the proxy ramp SD.
        ramp_sd = np.sqrt(ramp_variance)
        shift_sd = t * ramp_sd
        sigma = np.sqrt(nominal_var)
        var_low = max(0, sigma - shift_sd)**2
        var_high = (sigma + shift_sd)**2
        cross_bound = shift_sd * np.sqrt(np.diag(bin_cov))
        assert var_low - 1e-16 <= weights @ shifted_cal @ weights <= var_high + 1e-16
        row_cross_bound = t * np.sqrt(np.diag(ramp_cov)[:, None] * np.diag(cov)[retained])
        print('Pantheon+ conditional R22 proxy slope, fixed and reweighted variances [mag^2], reweighted M_B:',
              beta, weights @ shifted_cal @ weights, projected_var, new_weights @ (mb - t * relative))
        if beta == CLAIM:
            print('Benchmark reweighting-only 20-bin cross shifts [mag^2]:',
                  (projected_cross - nominal_cross).tolist())
        print('Reweighting-only max |20-bin cross shift|, nominal-weight variance envelope,'
              ' max |20-bin direct cross shift| bound, max raw-cell bound [mag^2]:',
              np.max(np.abs(projected_cross - nominal_cross)), (float(var_low), float(var_high)),
              cross_bound.max(), row_cross_bound.max())

    np.testing.assert_allclose(nominal_var, 0.03010569167702003**2, atol=1e-15, rtol=0)
    np.testing.assert_allclose(np.max(np.abs(nominal_cross)), 2.3968191040918726e-05, atol=1e-15, rtol=0)


def same_host_comparison(table):
    # R24 Table A1 Cepheids, F25 Table 2 TRGB, H0DN host-only errors.
    # Keep the same reduction used by std.astronomy.ladder.same_host.
    contents = table.read_bytes()
    if hashlib.sha256(contents).hexdigest() != '902b537baf2999a5e0a4006aa714c5068f0900d0f9fe8335d215c55e9a32ba11':
        raise ValueError('paired host table differs from the pinned reduction')
    rows = json.loads(contents)['rows']

    def column(name):
        return np.array([float(row['values'][name]) for row in rows])

    cepheid = column('mu_ceph_r24_printed') - .001 - ANCHOR
    trgb = column('mu_trgb_f115w') - ANCHOR
    ceph_cov = np.diag(column('sigma_ceph_h0dn_host')**2) + .025**2
    trgb_cov = np.diag(column('sigma_trgb_host')**2) + .025**2
    for slope in (0, .07, CLAIM):
        # Distant-host brightening is proportional to the latent true
        # distance modulus above the anchor. M101 falls below the pivot.
        a = np.where(trgb > 0, 1 - slope, 1)
        residual = cepheid - a * trgb
        cov = ceph_cov + a[:, None] * trgb_cov * a[None, :]
        chi2 = residual @ np.linalg.solve(cov, residual)
        # Each TRGB row alone puts its host on this side of the pivot for
        # every joint fit at least as good as the reported minimum.
        if np.any(trgb**2 / np.diag(trgb_cov) <= chi2):
            raise ValueError('a host could cross the pivot; profile both branches')
        print('Paired Cepheid−TRGB slope, profiled chi2:', slope, chi2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ladder-cache', type=Path, help='fetch or verify the pinned Pantheon+ and R22 inputs')
    parser.add_argument('--paired-table', type=Path, help='std/data/cchp_r24_paired.table.json')
    args = parser.parse_args()
    jwst_comparison()
    if args.ladder_cache:
        pantheon_response(args.ladder_cache, *r22_response(args.ladder_cache))
    if args.paired_table:
        same_host_comparison(args.paired_table)
