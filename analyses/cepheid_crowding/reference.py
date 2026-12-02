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

    # If the ramp depends on latent true moduli (as in Figure 8), change the
    # response design and refit at fixed beta, including the shared anchor.
    distant = cepheids & ((hosts @ (relative > 0)) == 1)
    altered = design.copy()
    altered[distant, :37] *= 1 - CLAIM
    altered[distant, 37] += CLAIM
    observed = y - CLAIM * ANCHOR * distant
    q2, r2 = np.linalg.qr(solve_triangular(lower, altered, lower=True))
    center2 = solve_triangular(r2, q2.T @ solve_triangular(lower, observed, lower=True))
    np.testing.assert_array_equal(center2[:37] > ANCHOR + center2[37], relative > 0)
    mb_axis = np.eye(47)[42]
    print('Latent-host refit at benchmark, M_B, H0, M_B SE (baseline, refit):',
          center2[42], 10**(center2[46] / 5),
          *(np.linalg.norm(solve_triangular(t.T, mb_axis, lower=True)) for t in (r, r2)))

    # R22 Table 6 column b drops every SN. Retain the geometric, Cepheid
    # and calibration equations; drop the now-unidentified M_B and 5 log H0.
    keep = design[:, 42] == 0
    ceph_design = np.delete(design[keep], [42, 46], axis=1)
    ceph_lower = cholesky(cov[np.ix_(keep, keep)], lower=True)
    ceph_q, ceph_r = np.linalg.qr(solve_triangular(ceph_lower, ceph_design, lower=True))
    ceph_center = solve_triangular(ceph_r, ceph_q.T @ solve_triangular(ceph_lower, y[keep], lower=True))
    return ceph_center[:37], ANCHOR + ceph_center[37]


def pantheon_response(cache, ceph_hosts, ceph_anchor):
    for host, path, digest in FILES:
        if path.endswith(('SH0ES.dat', 'STAT+SYS.cov')):
            fetch(cache, host, path, digest)
    rows = load_table(cache / 'Pantheon+SH0ES.dat')
    cov, _ = load_cov(cache / 'Pantheon+SH0ES_STAT+SYS.cov')
    cal = np.array([int(row['IS_CALIBRATOR']) == 1 for row in rows])
    flow = np.array([int(row['USED_IN_SH0ES_HF']) == 1 for row in rows])
    cid = np.array([row['CID'] for row in rows])
    z = np.array([float(row['zHD']) for row in rows])
    retained = ~np.isin(cid, cid[cal | flow]) & (z > .01)
    hosts = np.array([float(row['CEPH_DIST']) for row in rows])[cal]
    mb = np.array([float(row['m_b_corr']) for row in rows])[cal] - hosts
    assert (len(hosts), len(np.unique(hosts)), retained.sum()) == (77, 37, 1298)
    assert set(cid[cal][hosts <= ANCHOR]) == {'2011fe'}
    # This comparison of the 37 sorted values checks numerical agreement.
    # It does not identify a cross-release covariance of individual hosts.
    difference = np.sort(ceph_hosts) - np.unique(hosts)
    print('R22 no-SN anchor; range of sorted R22 minus Pantheon+ host moduli:',
          ceph_anchor, difference.min(), difference.max())

    ccal = cov[np.ix_(cal, cal)]
    weights = cho_solve(cho_factor(ccal), np.ones(len(hosts)))
    weights /= weights.sum()
    print('Pantheon+ calibrator M_B, SE [mag]:', weights @ mb, np.sqrt(weights @ ccal @ weights))
    for anchor in (ANCHOR, ceph_anchor):
        relative = np.maximum(hosts - anchor, 0)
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
    cross = weights @ cov[np.ix_(cal, retained)] @ precision_columns @ bin_cov
    joint = np.block([[np.array([[weights @ ccal @ weights]]), cross[None, :]],
                      [cross[:, None], bin_cov]])
    cholesky(joint)
    print('Nominal fixed-template calibrator-to-20-bin covariance [mag^2]:', cross.tolist())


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
        ceph_hosts, ceph_anchor = r22_response(args.ladder_cache)
        pantheon_response(args.ladder_cache, ceph_hosts, ceph_anchor)
    if args.paired_table:
        same_host_comparison(args.paired_table)
