"""Inject cold + baryon spectra into synthetic redshift-space correlation multipoles."""

from dataclasses import dataclass

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import dst, idst
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular
from scipy.optimize import least_squares
from scipy.signal import find_peaks
from scipy.special import sici

from solvers import EDGES, require

# DR2 II, Tables 2-3 (N and square degrees), validation Tables 2-3 (b, f, R, parallel damping).
TRACERS = (
    ("BGS", 1188526, 12355, 1.5, .69, 15, 8),
    ("LRG1", 1052151, 10031, 2., .83, 15, 6),
    ("LRG2", 1613562, 10031, 2., .83, 15, 6),
    ("LRG3+ELG1", 4540343, 10031, 1.6, .86, 15, 6),
    ("ELG2", 3797271, 10352, 1.2, .90, 15, 6),
    ("QSO", 1461588, 11181, 2.1, .93, 30, 6),
)
S = np.arange(62., 151., 4.)
SHELL = (S+2)**3 - (S-2)**3


def eh(k, params):
    """Eisenstein & Hu (1998) Eqs. 26, 28-31. Only for flattening the envelopes."""
    b = float(params["omega_b"])
    om = b + float(params["omega_cdm"])
    f = b / om
    a = 1 - .328*np.log(431*om)*f + .38*np.log(22.3*om)*f**2
    r = 44.5*np.log(9.83/om)/np.sqrt(1 + 10*b**.75)
    x = k*float(params["h"])
    q = x*(2.7255/2.7)**2 / (om*(a + (1-a)/(1+(.43*r*x)**4)))
    log_factor = np.log(2*np.e + 1.8*q)
    return k**float(params["n_s"]) * (log_factor / (log_factor + (14.2 + 731/(1 + 62.5*q))*q*q))**2


def extrema(fid, params):
    k = np.linspace(.01, .6, 11801)
    logp = CubicSpline(np.log(fid.k), np.log(fid.pk[0]))
    y = logp(np.log(k)) - np.log(eh(k, params))
    peaks = tuple(k[find_peaks(s*y, prominence=.0008, distance=400)[0]] for s in (-1, 1))
    require(all(len(x) >= 6 for x in peaks), "insufficient BAO extrema")
    return peaks


def peak_smooth(logp, k, lin, params, fid, peaks):
    base = eh(k, params)
    ratio = CubicSpline(np.log(k), logp(np.log(k)) - np.log(base))
    envelopes = []
    for x in peaks:
        knots = np.r_[k[k < .001], x * (fid.h*fid.rd)/(lin.h*lin.rd), k[k > .65]]
        envelope = CubicSpline(np.log(knots), ratio(np.log(knots)))
        envelopes.append(np.exp(envelope(np.log(k))))
    return np.mean(envelopes, axis=0)*base


def sine_smooth(logp, k):
    """Independent split without r_d, common peak positions or an analytic template."""
    n, end = 8192, 3.6
    x = (np.arange(n)+.5)*end/n
    coef = dst(np.log(x) + logp(np.log(x)), norm="ortho")
    radius = np.pi*np.arange(1, n+1)/end
    for parity in (0, 1):
        r, y = radius[parity::2], coef[parity::2]
        keep = (r < 65) | (r > 145)
        smooth = CubicSpline(r[keep], (r*r*y)[keep])
        y[~keep] = smooth(r[~keep])/r[~keep]**2
    lognw = idst(coef, norm="ortho") - np.log(x)
    use = (x > .01) & (x < 1.5)
    anchors = (k < .001) | (k > 2.)
    nodes, values = np.r_[x[use], k[anchors]], np.r_[lognw[use], logp(np.log(k[anchors]))]
    order = np.argsort(nodes)
    return np.exp(CubicSpline(np.log(nodes[order]), values[order])(np.log(k)))


class Split:
    def __init__(self, lin, params, i, fid, peaks):
        self.lin, self.index = lin, i
        logp = CubicSpline(np.log(lin.k), np.log(lin.pk[i+1]), extrapolate=False)
        k = np.geomspace(.0001, 3., 4096)
        smooth = sine_smooth(logp, k) if peaks is None else peak_smooth(logp, k, lin, params, fid, peaks)
        self.nw = CubicSpline(k, smooth, extrapolate=False)
        self.w = CubicSpline(k, np.exp(logp(np.log(k))) - smooth, extrapolate=False)


def dilations(perp, para):
    return np.array([np.cbrt(perp**2 * para), para/perp])


def axes(iso, ap):
    return iso * np.array([ap**(-1/3), ap**(2/3)])


def mapped(k, mu, perp, para):
    radial = mu / para
    ratio = np.sqrt((1-mu**2)/perp**2 + radial**2)
    return k * ratio, radial / ratio


def bessel(ell, k):
    """Volume-averaged i^ell j_ell using exact shell primitives."""
    def primitive(x):
        if ell == 0:
            return np.sin(x) - x*np.cos(x)
        return 4*np.sin(x) - x*np.cos(x) - 3*sici(x)[0]
    x = k[None, :]
    return 3*(primitive((S+2)[:, None]*x) - primitive((S-2)[:, None]*x)) / (SHELL[:, None]*x**3)


def pcs(x):
    u = np.abs(x)
    return (np.maximum(2-u, 0)**3 - 4*np.maximum(1-u, 0)**3) / 6


class Grid:
    def __init__(self, fine=False):
        step, end, nodes = (.001, 2.5, 16) if fine else (.002, 2., 10)
        k = np.arange(step/2, end, step)
        taper = .5*(1 + np.cos(np.pi*np.clip(2*k/end - 1, 0, 1)))
        mu, w = leggauss(nodes)
        self.k = k[:, None]
        self.mu = (mu+1)/2
        self.weight = w/2
        self.moments = np.array([np.ones(nodes), 2.5*(3*self.mu**2 - 1)])
        self.measure = (step/(2*np.pi**2)) * k**2 * taper
        self.j = [bessel(ell, k) for ell in (0, 2)]

    def transform(self, pkmu, n):
        poles = pkmu @ (self.moments[:n]*self.weight).T
        return np.concatenate([self.j[i] @ (self.measure*poles[:, i]) for i in range(n)])

    def covariance(self, power, n, volume, density):
        # Integrate the white shot^2 term analytically through k=infinity.
        shot = 1/density
        rows = []
        for a in range(n):
            line = []
            for b in range(n):
                weights = self.weight*self.moments[a]*self.moments[b]
                variance = (power*(power+2*shot)) @ weights
                block = (self.j[a] * (self.measure*variance)) @ self.j[b].T
                if a == b:
                    block += np.diag((4*a+1)*shot**2 / (4*np.pi/3*SHELL))
                line.append(block)
            rows.append(line)
        cov = 2/volume * np.block(rows)
        return (cov + cov.T)/2

    def nuisance(self, n, scale):
        mono = np.column_stack((np.ones(len(S)), (.02*S/(2*np.pi))**2))
        if n == 1:
            return mono
        quad = [self.j[1] @ (self.measure*pcs(self.k[:, 0]/scale-j)) for j in (0, 1)]
        return np.block([[mono, np.zeros((len(S), 4))],
                         [np.zeros_like(mono), mono, np.column_stack(quad)]])


def power(k, mu, split, b, f, sigmas, perp, para, dilation=None):
    """Grid-space broadband plus damped wiggles. Only the latter move in the fit."""
    smooth = split.nw(k) * ((b+f*mu**2)/(1+.5*(sigmas*k*mu)**2))**2
    if dilation is not None:
        k, mu = mapped(k, mu, *dilation)
    damping = np.exp(-.5*k*k*(perp**2 + (para**2-perp**2)*mu**2))
    return smooth + split.w(k)*(b+f*mu**2)**2*damping


@dataclass
class Fit:
    truth: np.ndarray
    fitted: np.ndarray
    cost: float

    @property
    def shift(self):
        return self.fitted / self.truth - 1

    def flagged(self, mono):
        return bool(abs(self.shift[0]) > .001 or (not mono and abs(self.shift[1]) > .002))


class FitRefused(ValueError):
    pass


class Experiment:
    def __init__(self, grid, template):
        self.grid = g = grid
        self.template = t = template
        self.i = i = t.index
        self.n = n = 1 if i == 0 else 2
        _, count, area, self.bias, self.frec, self.radius, self.parallel = TRACERS[i]
        lo, hi = (EDGES.index(.8), EDGES.index(2.1)) if i == 5 else (i, i+1)
        shell = (t.lin.h*t.lin.dm[7:])**3
        volume = area*(np.pi/180)**2*(shell[hi] - shell[lo])/3
        self.growth = t.lin.growth[i]
        fid_power = power(g.k, g.mu, t, self.bias, self.growth, 2, 3, self.parallel)
        self.volume, self.density = volume, count/volume
        self.cov = g.covariance(fid_power, n, volume, self.density)
        W = solve_triangular(np.linalg.cholesky(self.cov), np.eye(n*len(S)), lower=True)
        M = W @ g.nuisance(n, 2*np.pi/(t.lin.rd*t.lin.h))
        # Two Gaussian spline amplitudes; the constants and s^2 have flat priors.
        if n == 2:
            M = np.vstack((M, np.eye(6)[-2:] / 1e4))
            W = np.vstack((W, np.zeros((2, W.shape[1]))))
        Q, _ = np.linalg.qr(M, mode="complete")
        self.profile = Q[:, M.shape[1]:].T @ W

    def template_vector(self, iso, ap, b, dbeta, sigmas, perp, para):
        g = self.grid
        pk = power(g.k, g.mu, self.template, b, dbeta*self.growth, sigmas, perp, para,
                   axes(iso, ap))
        return g.transform(pk, self.n)

    def displacement(self, source, geom, bias):
        """Orientation-averaged variance of the residual pair displacement in native units."""
        g, m = self.grid, source.lin
        k, mu2, f = g.k, g.mu**2, m.growth[self.i]
        ratio2 = geom[0]**2*(1-mu2) + geom[1]**2*mu2
        mu_grid2 = mu2 * geom[1]**2/ratio2
        filt = np.exp(-.5*k*k*ratio2*self.radius**2) / (self.bias + self.frec*mu_grid2)
        shot = geom[0]**2 * geom[1] / self.density
        pair = 1 - np.sinc(k*m.h*m.rd/np.pi)
        measure = 2*g.measure[:, None]/k**2
        result = []
        for j, weight in enumerate(((1-mu2)/2, mu2)):
            correction = (1 + j*self.frec)*geom[j]**2/ratio2 * filt
            residual = 1 + j*f - correction*(bias + f*mu2)
            variance = source.nw(k)*residual**2 + shot*correction**2
            result.append(np.sum(measure*pair*variance*weight*g.weight))
        return np.sqrt(result)

    def damping(self, source, geom, mode):
        bias = self.bias
        widths = np.array([3., self.parallel])
        if mode in ("response", "bias"):
            if mode == "bias" and self.i == 4:
                bias = 1.4
            widths *= (self.displacement(source, geom, bias)
                       / self.displacement(self.template, np.ones(2), self.bias))
        else:
            require(mode == "full", "unknown injection")
        return bias, widths

    def inject(self, source, mode="full", with_cov=False):
        require(source.index == self.i, "mismatched tracer")
        t, m, i, g = self.template.lin, source.lin, self.i, self.grid
        q = np.array([m.dm[i]/t.dm[i], m.dh[i]/t.dh[i]])
        truth = dilations(*q)*[t.rd/m.rd, 1]
        if mode == "wiggles":
            # Isolate changes of fractional oscillations at fixed k r_d.
            iso, ap = truth
            k, mu = mapped(g.k, g.mu, *axes(iso, 1 if self.n == 1 else ap))
            native = k*t.rd*t.h/(m.rd*m.h)
            damping = np.exp(-.5*k*k*(9+(self.parallel**2-9)*mu**2))
            oscillation = self.template.nw(k) * source.w(native) / source.nw(native)
            pk = self.template.nw(g.k)*((self.bias + self.growth*g.mu**2)/(1+2*(g.k*g.mu)**2))**2
            pk = pk + oscillation * (self.bias+self.growth*mu**2)**2*damping
        else:
            # In h/Mpc the mapping includes h, in D/r_d it cancels.
            geom = q*(m.h/t.h)
            k, mu = mapped(g.k, g.mu, *geom)
            bias, widths = self.damping(source, geom, mode)
            pk = power(k, mu, source, bias, m.growth[i], 2, *widths)
            pk /= geom[0]**2 * geom[1]
        mean = g.transform(pk, self.n)
        if with_cov:
            return truth, mean, g.covariance(pk, self.n, self.volume, self.density)
        return truth, mean

    def fit(self, truth, data, limit=120, start=(1., 1.)):
        x0 = np.array([*start, self.bias, 1., 2., 3., float(self.parallel)])
        lo = np.array([.8, .8, .2, .7, 0, 0, 0])
        hi = np.array([1.2, 1.2, 4., 1.3, np.inf, np.inf, np.inf])
        free = [0, 2, 4, 5, 6] if self.n == 1 else list(range(7))
        if self.n == 1:
            x0[1] = 1
        require(data.shape == (self.n*len(S),) and np.isfinite(data).all(), "bad mock vector")

        def residual(x):
            pars = x0.copy()
            pars[free] = x
            diff = self.profile @ (self.template_vector(*pars) - data)
            return np.r_[diff, (pars[4:] - x0[4:])/[2., 1., 2.]]

        fit = least_squares(residual, x0[free], bounds=(lo[free], hi[free]), x_scale="jac",
                            ftol=1e-10, xtol=1e-10, gtol=1e-9, max_nfev=limit)
        if not fit.success:
            raise FitRefused("solver work limit" if fit.status == 0 else fit.message)
        if np.any(fit.active_mask[:self.n]):
            raise FitRefused("dilation at prior boundary")
        return Fit(truth, np.array([fit.x[0], fit.x[1] if self.n == 2 else 1.]), 2*fit.cost)


def paired_noise(test, source):
    """Antithetic pairs keep the Monte Carlo error distinct from the noise per fit."""
    truth, mean, cov = test.inject(source, with_cov=True)
    ref = test.template_vector(truth[0], truth[1] if test.n == 2 else 1,
                               test.bias, 1, 2, 3, test.parallel)
    roots = [np.linalg.cholesky(c) for c in (test.cov, cov)]
    rng = np.random.Generator(np.random.PCG64(260408530 + test.i))
    samples = np.empty((32, 2, 3, test.n))
    for group in samples:
        normal = rng.standard_normal(len(mean))
        fixed, varied = (L @ normal for L in roots)
        for group_sign, sign in zip(group, (-1, 1), strict=True):
            for j, (signal, eps) in enumerate(((ref, fixed), (mean, fixed), (mean, varied))):
                try:
                    fit = test.fit(truth, signal + sign*eps)
                except FitRefused as err:
                    if str(err) != "dilation at prior boundary":
                        raise
                    group_sign[j] = np.nan
                else:
                    group_sign[j] = fit.shift[:test.n]
    for j, label in ((1, "fixed"), (2, "varied")):
        paired = samples[:, :, j] - samples[:, :, 0]
        ok = np.isfinite(paired).all(axis=(1, 2))
        require(ok.sum() > 1, "insufficient complete noise pairs")
        differences = paired[ok].mean(axis=1)
        means = differences.mean(axis=0)
        se = differences.std(ddof=1, axis=0)/np.sqrt(ok.sum())
        scatter = samples[ok, :, j].reshape(-1, test.n).std(axis=0)
        refused = np.isnan(paired[:, :, 0]).sum()
        for axis in range(test.n):
            yield (TRACERS[test.i][0], label, ("iso", "AP")[axis], refused, ok.sum(),
                   100*means[axis], 100*se[axis], 100*scatter[axis])
