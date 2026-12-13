"""A separate mode-coupling injection after symmetric reconstruction. See README."""

import numpy as np
from numpy.polynomial.legendre import leggauss

import recovery as r
from solvers import require

VARIANTS = ((.35, 0), (.25, 0), (.45, 0), (.35, -1), (.35, 1))
HEADER = ("grid", "tracer", "cut_h_Mpc", "b2", "axis", "fid_change_pct", "ede_change_pct",
          "difference_pct", "fid_shift_pct", "ede_shift_pct", "flag_ede")


def kernel(k, mu, p, q, nu, phi_cos, geom, bias, f, b_rec, f_rec, radius):
    """Redshift-space Z2 with b2=bs=0, followed by the common shift of Eq. 23."""
    kz = k*mu
    pz = p*(nu*mu + np.sqrt((1-mu**2)*(1-nu**2))*phi_cos)
    qz = kz-pz
    z1p, z1q = bias + f*(pz/p)**2, bias + f*(qz/q)**2
    cosine = (k*nu-p)/q
    advect = .5*cosine*(p/q + q/p)
    F2 = (5 + 2*cosine**2)/7 + advect
    G2 = (3 + 4*cosine**2)/7 + advect
    z2 = bias*F2 + f*mu**2*G2 + .5*f*kz*(pz/p**2*z1q + qz/q**2*z1p)
    a, b = geom**2

    def shift(x, xz, kx):
        grid2 = a*x**2 + (b-a)*xz**2
        dot = a*kx + ((1+f_rec)*b - a)*kz*xz
        return dot * np.exp(-.5*radius**2*grid2)/(b_rec*grid2 + f_rec*b*xz**2)

    return z2 - .5*z1p*z1q*(shift(p, pz, k*p*nu) + shift(q, qz, k*(k-p*nu)))


class Quadrature:
    def __init__(self, fine):
        self.step, nmu, np_, nnu, nphi = (.004, 8, 64, 40, 8) if fine else (.006, 6, 48, 28, 6)
        self.k = np.arange(.5*self.step, 1.2, self.step)
        mu, w = leggauss(nmu)
        self.mu, self.w = (mu+1)/2, w/2
        x, w = leggauss(np_)
        self.x, self.wp = (x[:, None, None]+1)/2, w[:, None, None]/2
        x, w = leggauss(nnu)
        self.u, self.wn = (x[None, :, None]+1)/2, w[None, :, None]/2
        self.cos = np.cos(np.pi*(np.arange(nphi)+.5)/nphi)

    def integral(self, k, mu, source, args):
        # q=|k-p| >= p. Split p where the allowed angular interval changes.
        p = np.concatenate((.0001 + (k/2-.0001)*self.x, k/2 + (.9-k/2)*self.x))
        dp = np.concatenate(((k/2-.0001)*self.wp, (.9-k/2)*self.wp))
        width = 1+np.minimum(1, k/(2*p))
        nu = width*self.u - 1
        q = np.sqrt(k*k + p*p - 2*k*p*nu)
        z2 = kernel(k, mu, p, q, nu, self.cos, *args)
        mean, square = z2.mean(axis=-1, keepdims=True), (z2*z2).mean(axis=-1, keepdims=True)
        a, b = source.nw(p), source.nw(q)
        c, d = source.w(p), source.w(q)
        # 2 Wick contractions, twice the half-domain, azimuth averaged.
        weights = (dp*p**2 * self.wn*width / np.pi**2) * (a*d + b*c + c*d)
        return np.array([np.sum(weights * (square + b2*mean + .25*b2**2)
                                * np.exp(-(p**4 + q**4)/cut**4)) for cut, b2 in VARIANTS])

    def correction(self, test, source):
        m, t, i = source.lin, test.template.lin, test.i
        geom = np.array([m.dm[i]/t.dm[i], m.dh[i]/t.dh[i]])*(m.h/t.h)
        bias, widths = test.damping(source, geom, "response")
        args = (geom, bias, m.growth[i], test.bias, test.frec, test.radius)
        k, mu = r.mapped(self.k[:, None], self.mu, *geom)
        require(.0002 < k.min() and k.max() < 1.8, "loop quadrature outside domain")
        damping = np.exp(-.5*k*k*((1-mu**2)*widths[0]**2 + mu**2*widths[1]**2))
        pk = np.array([[self.integral(x, y, source, args) for x, y in zip(ks, mu, strict=True)]
                       for ks in k])
        pk *= (damping / (geom[0]**2*geom[1]))[:, :, None]
        measure = self.step*self.k**2/(2*np.pi**2)
        moments = (np.ones_like(self.mu), 2.5*(3*self.mu**2 - 1))
        poles = []
        for j in range(test.n):
            power = np.einsum("kmv,m->kv", pk, self.w*moments[j])
            poles.append(r.bessel(2*j, self.k) @ (measure[:, None]*power))
        return np.vstack(poles).T


def shifts(test, source, quadrature):
    truth, mean = test.inject(source, "response")
    base = test.fit(truth, mean)
    results = []
    for dx in quadrature.correction(test, source):
        new = test.fit(truth, mean+dx)
        results.append((new, new.shift - base.shift))
    return results


def experiment(models, params):
    fid = models["fid"]
    peaks = r.extrema(fid, params["fid"])
    grid = r.Grid(fine=True)
    yield HEADER
    for fine in (False, True):
        quad = Quadrature(fine)
        for i, (tracer, *_) in enumerate(r.TRACERS):
            print("22 term", "fine" if fine else "base", tracer, flush=True)
            template = r.Split(fid, params["fid"], i, fid, peaks)
            test = r.Experiment(grid, template)
            source = r.Split(models["ede"], params["ede"], i, fid, peaks)
            control, scalar = [shifts(test, point, quad) for point in (template, source)]
            for (cut, b2), (f, df), (e, de) in zip(VARIANTS, control, scalar, strict=True):
                for a, axis in enumerate(("iso", "AP")[:test.n]):
                    yield ("fine" if fine else "base", tracer, cut, b2, axis, 100*df[a], 100*de[a],
                           100*(de[a]-df[a]), 100*f.shift[a], 100*e.shift[a],
                           abs(e.shift[a]) > (.001 if a == 0 else .002))
