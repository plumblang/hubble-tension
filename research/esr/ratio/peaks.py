"""Can an anisotropic peak be extracted from the two actual DR1 two-point functions?

This is a development measurement using a template trained on the DR1 EZmocks.
No fiducial sound-horizon length enters. Failure includes a peak riding a grid edge.
"""

import numpy as np
from scipy.linalg import block_diag, solve_triangular
from scipy.optimize import least_squares, minimize
from scipy.special import eval_legendre

from joint import MAIN, Bench, load_results, ratio
from multipoles import TAGS, field, source_check, sources
from releases import FOCUS, options, write

# DESI fiducial only for interpreting input separations. Matter + Lambda approximation.
OM = (0.02237 + 0.1200 + 0.00064420) / 0.6736**2
Q = np.arange(150, 251) / 200.0
I0 = 50
SEPARATIONS = np.arange(2.0, 200.0, 4.0)
BASELINES = {
    "base": (52.0, 148.0, 2, (-2, -1, 0, 1)),
    "ell4": (52.0, 148.0, 3, (-2, -1, 0, 1)),
    "wide": (48.0, 160.0, 2, (-2, -1, 0, 1)),
    "smooth": (52.0, 148.0, 2, (-2, -1, 0)),
}
MK = 500


def fid(z, om=OM, rad=0.0):
    x = 1 + np.asarray(z)
    return 1 / np.sqrt(1 + om * (x**3 - 1) + rad * (x**4 - 1))


def angular(n):
    u, w = np.polynomial.legendre.leggauss(n)
    u = 0.5 * (u + 1)
    return u * u, np.stack(
        [(2 * l + 1) * eval_legendre(l, u) * w / 2 for l in (0, 2, 4)]
    )


class Peak:
    def __init__(self, data, limits, training=MK):
        lower, upper, order, powers = limits
        self.d, self.training = data, training
        self.selected = np.zeros((3, 50), bool)
        self.selected[:order] = (SEPARATIONS >= lower) & (SEPARATIONS < upper)
        use = self.selected[:, 5:].flatten()
        L = np.linalg.cholesky(data.cov[np.ix_(use, use)])
        # Whiten first. Then remove a separate broad component in every multipole.
        self.s = data.theory_s
        M = solve_triangular(L, data.window[self.selected.flatten()], lower=True)
        basis = np.stack([(self.s / 100) ** p for p in powers], axis=1)
        B = M[:, : 200 * order] @ block_diag(*([basis] * order))
        if np.linalg.matrix_rank(B) != B.shape[1]:
            raise ValueError("broadband rank")
        proj = np.linalg.qr(B, mode="complete")[0][:, B.shape[1] :].T
        self.W = proj @ M
        self.A = solve_triangular(L.T, proj.T, lower=False).T
        self.mock = data.mocks[:, self.selected] @ self.A.T
        self.real = self.A @ data.recovered[self.selected]
        self.mean = self.mock[:training].mean(axis=0)
        self.kernel = self.learn()

    def learn(self):
        def residual(s):
            centre, width, contrast, anisotropy = s
            v = contrast * 1e-3 * np.exp(-0.5 * ((self.s - centre) / width) ** 2)
            return self.W @ np.r_[v, anisotropy * v, v * 0] - self.mean

        starts = (
            [102.0, 8.0, 2.0, 0.2],
            [95.0, 12.0, 1.0, 0.0],
            [110.0, 6.0, 1.0, 0.5],
        )
        opts = [
            least_squares(
                residual,
                x,
                bounds=([88.0, 3.0, 0.0, -0.9], [116.0, 18.0, 15.0, 1.8]),
                gtol=1e-10,
                ftol=1e-12,
                xtol=1e-12,
            )
            for x in starts
        ]
        r = min(opts, key=lambda o: o.cost)
        if not r.success or np.any(r.active_mask[:3]):
            raise ValueError(("unstable training peak", r.x, r.active_mask))
        self.mean_misfit = 2 * r.cost
        self.active = int(np.any(r.active_mask))
        return r.x

    def signal(self, qpar, qper, nmu=24):
        """Project the dilated feature into true-angle P0,P2 then the observed window."""
        a, b = np.broadcast_arrays(qpar, qper)
        mu2, P = angular(nmu)
        centre, width, contrast, anis = self.kernel
        scale = a.flatten()[:, None] ** 2 * mu2 + b.flatten()[:, None] ** 2 * (1 - mu2)
        true_mu2 = a.flatten()[:, None] ** 2 * mu2 / scale
        amp = contrast * 1e-3 * (1 + anis * (3 * true_mu2 - 1) / 2)
        vals = np.empty((a.size, self.W.shape[0]))
        for start in range(0, a.size, 128):
            part = slice(start, start + 128)
            x = (np.sqrt(scale[part, :, None]) * self.s - centre) / width
            v = amp[part, :, None] * np.exp(-0.5 * x * x)
            vals[part] = (P @ v).reshape(len(x), -1) @ self.W.T
        return vals.reshape(*a.shape, -1)

    def table(self):
        s = self.signal(Q[:, None], Q[None, :])
        check = np.array([0.75, 0.88, 1.0, 1.16, 1.25])
        err = np.max(
            abs(self.signal(check, check[::-1]) - self.signal(check, check[::-1], 64))
        )
        if err > 1e-5:
            raise ValueError(("angular quadrature", err))
        self.integration_gap = err
        unit = s / np.linalg.norm(s, axis=-1, keepdims=True)
        return unit.reshape(-1, len(self.real))

    def evaluate(self):
        self.templates = self.table()
        y = np.vstack([self.real, self.mock[self.training :], self.mean])
        self.radial, self.per_index, self.power = self.surfaces(y)
        self.truth = self.signal(1.0, 1.0)
        self.best = np.argmax(self.radial, axis=1)
        at = self.per_index[np.arange(len(y)), self.best]
        self.perp = at
        return self

    def surfaces(self, y):
        signal = np.maximum(0.0, y @ self.templates.T) ** 2
        power = signal.reshape(len(y), len(Q), len(Q))
        return power.max(axis=2), power.argmax(axis=2), power

    def stats(self):
        i = self.best
        a = Q[i]
        b = Q[self.perp]
        v = np.max(self.radial, axis=1)
        x = v - self.radial[:, I0]
        y = v - self.power[:, I0, I0]
        return a, b, v, x, y


def clipped(i):
    return (i == 0) | (i == len(Q) - 1)


def ratio_grid(low, high):
    loss = (
        low.max(axis=1)[:, None, None]
        + high.max(axis=1)[:, None, None]
        - low[:, :, None]
        - high[:, None, :]
    )
    null = loss.diagonal(axis1=1, axis2=2).min(axis=1)
    return null, loss[0]


def segments(cost, limit):
    mask = cost <= limit
    start = np.flatnonzero(mask & ~np.r_[False, mask[:-1]])
    end = np.flatnonzero(mask & ~np.r_[mask[1:], False])
    return "|".join(f"{Q[i]:.3f}-{Q[j]:.3f}" for i, j in zip(start, end, strict=True))


def summarize(args, tag, peaks, z, fiducial):
    records, measure, simulations, radial = [], [], [], []
    for p in peaks:
        a, b, v, x, _y = p.stats()
        s = slice(1, -1)
        edge = clipped(p.best) | clipped(p.perp)
        m = np.max(p.radial[0]) - p.radial[0]
        records.append(
            [
                tag,
                p.d.label,
                p.d.z,
                *p.kernel,
                p.active,
                p.mean_misfit,
                len(p.real),
                np.max(abs(p.d.recovered[:, 5:] - p.d.obs[:, 5:])),
                p.integration_gap,
                a[0],
                b[0],
                v[0],
                x[0],
                a[-1],
                b[-1],
                np.mean(edge[s]),
                *np.quantile(a[s], [0.16, 0.50, 0.84]),
                np.mean(x[s] <= 1.0),
                np.mean(x[s] <= 3.841458821),
                segments(m, 1.0),
                segments(m, 3.841458821),
            ]
        )
        radial.extend(
            [tag, p.d.label, q, delta, Q[j]]
            for q, delta, j in zip(Q, m, p.per_index[0], strict=True)
        )
    l, h = peaks
    point = Q[h.best] / Q[l.best] * fiducial
    boundary = clipped(l.best) | clipped(h.best) | clipped(l.perp) | clipped(h.perp)
    delta, surface = ratio_grid(l.radial, h.radial)
    s = slice(1, -1)
    limit = np.quantile(delta[s], 0.95, method="higher")
    rr = fiducial * Q[None, :] / Q[:, None]

    def interval(t):
        ii, jj = np.where(surface <= t)
        r = rr[ii, jj]
        bound = (
            clipped(ii)
            | clipped(jj)
            | clipped(l.per_index[0, ii])
            | clipped(h.per_index[0, jj])
        )
        return r.min(), r.max(), int(bound.any())

    shifted = ratio_grid(l.radial[s], np.roll(h.radial[s], 137, axis=0))[0]
    measure.append(
        [
            tag,
            *z,
            fiducial,
            point[0],
            int(boundary[0]),
            delta[0],
            *interval(1.0),
            *interval(3.841458821),
            *interval(limit),
            limit,
            point[-1],
            np.mean(boundary[s]),
            *np.quantile(point[s], [0.16, 0.5, 0.84]),
            np.mean(delta[s] <= 1.0),
            np.mean(delta[s] <= 3.841458821),
            np.quantile(shifted, 0.95, method="higher"),
        ]
    )
    for i in range(1, len(delta) - 1):
        simulations.append(
            [
                tag,
                l.training + i,
                *[
                    v
                    for p in peaks
                    for v in (
                        p.d.mock_z[l.training + i - 1],
                        Q[p.best[i]],
                        Q[p.perp[i]],
                        p.radial[i].max(),
                        p.radial[i].max() - p.radial[i, I0],
                    )
                ],
                point[i],
                delta[i],
                int(boundary[i]),
            ]
        )
    print(
        tag,
        "R peak",
        point[0],
        "DR1 3.84",
        interval(3.841458821),
        "mock edge",
        np.mean(boundary[s]),
        "95% mock loss",
        limit,
        flush=True,
    )
    return records, measure, simulations, radial


def recoveries(peaks, fits, z):
    # Controlled response to *added* dilations on the actual test mock fluctuations.
    # Preserves any residual mismatch between the trained mean and the template.
    rng = []
    for s, points in fits.items():
        for k in FOCUS[:7]:
            fit = points[k]
            r, I = fit.model.evaluate(np.array(z), fit.theta)
            # Choose common scaling so mean log dilation of the two bins vanishes.
            # The absolute acoustic scale is arbitrary for a ratio.
            from releases import MODELS

            r0, I0 = MODELS["lcdm"].evaluate(np.array(z), [70.0, OM])
            a, b = r / r0, I / I0
            scale = np.exp(-np.log(np.r_[a, b]).mean())
            a *= scale
            b *= scale
            if np.max(abs(np.r_[a, b] - 1)) > 0.2:
                raise ValueError("outside injection range")
            loc = []
            for p, x, y in zip(peaks, a, b, strict=True):
                data = p.mock[p.training :] + p.signal(x, y) - p.truth
                power, per, _ = p.surfaces(data)
                idx = power.argmax(axis=1)
                loc.append(
                    (Q[idx], clipped(idx) | clipped(per[np.arange(len(idx)), idx]))
                )
            reference = ratio(fit.model, fit.theta, z)
            estimates = loc[1][0] / loc[0][0] * r0[1] / r0[0]
            rng.append(
                [
                    s,
                    k,
                    *a,
                    *b,
                    reference,
                    *np.quantile(estimates, [0.16, 0.50, 0.84]),
                    np.mean(loc[0][1] | loc[1][1]),
                    np.median(estimates) - reference,
                ]
            )
    return rng


def extend(tag, peaks, scale):
    # Separate observed-data scan for truncation and mesh sensitivity.
    q = np.arange(100, 301) / 200
    rr = scale * q[None, :] / q[:, None]
    tables, details, scan = [], [], []
    for p in peaks:

        def power(par, p=p):
            y = p.signal(*par, nmu=48)
            return (max(0.0, y @ p.real) ** 2) / (y @ y)

        feat = p.signal(q[:, None], q[None, :], nmu=48)
        height = np.maximum(0.0, feat @ p.real) ** 2 / np.sum(feat**2, axis=2)
        if np.max(abs(height[50:151, 50:151] - p.power[0])) > 1e-6:
            raise ValueError("angular integration")
        prof = height.max(axis=1)
        tables.append(prof.max() - prof)
        best = np.unravel_index(height.argmax(), height.shape)
        opt = minimize(
            lambda x: -power(x),
            q[np.array(best)],
            bounds=[(0.5, 1.5)] * 2,
            method="Nelder-Mead",
            options={"xatol": 1e-9, "fatol": 1e-10},
        )
        if not opt.success or -opt.fun < prof.max() - 1e-7:
            raise ValueError("peak refinement")
        details.append([*opt.x, -opt.fun - prof.max(), q[height.argmax(axis=1)]])
        scan.extend(
            [tag, p.d.label, v, loss, b]
            for v, loss, b in zip(q, tables[-1], details[-1][-1], strict=True)
        )
    loss = np.add.outer(*tables)
    row = [
        tag,
        scale * details[1][0] / details[0][0],
        *(v for z in details for v in z[:3]),
    ]
    for target in [1.0, 3.841458821]:
        i, j = np.where(loss <= target)
        hit = (i == 0) | (j == 0) | (i == len(q) - 1) | (j == len(q) - 1)
        hit |= np.isin(details[0][-1][i], [q[0], q[-1]]) | np.isin(
            details[1][-1][j], [q[0], q[-1]]
        )
        row.extend([rr[i, j].min(), rr[i, j].max(), int(hit.any())])
    return row, scan


def run(args):
    source_check(args)
    sources(args)
    data = [field(args, t, 1000) for t in TAGS]
    z = tuple(d.z for d in data)
    fac = fid(z)
    scale = fac[1] / fac[0]
    rows, measure, simulations, radial = [], [], [], []
    expanded, scan = [], []
    for tag, baseline in BASELINES.items():
        peaks = [Peak(d, baseline).evaluate() for d in data]
        out = summarize(args, tag, peaks, z, scale)
        for dest, src in zip((rows, measure, simulations, radial), out, strict=True):
            dest.extend(src)
        broad, extended = extend(tag, peaks, scale)
        expanded.append(broad)
        scan.extend(extended)
        if tag == "base":
            b = Bench(args)
            fits = {
                s: load_results(args.out, s, "expanded", b.panel(s, "expanded"))
                for s in MAIN
            }
            write(
                args.out / "peak_injections.csv",
                "sample model qpar_l qpar_h qper_l qper_h target q16 q50 q84 edge median_shift",
                recoveries(peaks, fits, z),
            )
        del peaks
    write(
        args.out / "peak_templates.csv",
        "fit tracer z centre width height_milli quadrupole active mean_chi2 project_dim count_gap angular_gap qpar qper peak_power loss_qpar_null average_qpar average_qper edge q16 q50 q84 within_one within_3p84 radial_one radial_3p84",
        rows,
    )
    write(
        args.out / "peak_ratio.csv",
        "fit z_low z_high fiducial R edge loss_at_fid lo1 hi1 clipped1 lo3p84 hi3p84 clipped3p84 lo_mock hi_mock clipped_mock mock_cut R_mean_signal mock_edge mock_q16 mock_q50 mock_q84 within_one within_3p84 rolled_cut",
        measure,
    )
    write(
        args.out / "peak_validation.csv",
        "fit mock zl al bl sl delta_l zh ah bh sh delta_h R delta_R edge",
        simulations,
    )
    write(args.out / "peak_radial.csv", "fit tracer qpar loss qper", radial)
    write(
        args.out / "peak_extend.csv",
        "fit refined_R a_l b_l gain_l a_h b_h gain_h lo1 hi1 hit1 lo3p84 hi3p84 hit3p84",
        expanded,
    )
    write(args.out / "peak_extended_grid.csv", "fit tracer qpar loss qper", scan)
    obs = []
    for d in data:
        for l in range(3):
            for j in range(5, 50):
                samples = d.mocks[:, l, j]
                obs.append(
                    [
                        d.label,
                        2 * l,
                        SEPARATIONS[j],
                        d.recovered[l, j],
                        d.obs[l, j],
                        samples[:MK].mean(),
                        samples[MK:].mean(),
                        samples[MK:].std(ddof=1),
                        np.sqrt(d.cov[l * 45 + j - 5, l * 45 + j - 5]),
                    ]
                )
    write(
        args.out / "peak_observables.csv",
        "tracer ell s from_counts published train_mean eval_mean eval_sd rascalc_sd",
        obs,
    )


if __name__ == "__main__":
    run(options())
