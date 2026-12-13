"""Trace external distance inputs through the F115W colour fit and into the paired mean."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr

import calibration_figures
from calibration_points import colour_groups, compare_external, external, identify, linear, read
from inputs import ARXIV, HOSTS, evidence, page, require
from ladder import r22_table6
from tips import FIELDS, read_tables

SOURCES = {"H21.pdf": (ARXIV+"2101.12232v2", "db1ecbee2cfe7e993cf97bf6ebeed9d2cc91a1a21646bbd83e107783f5292c73")}


@dataclass
class Posterior:
    beta: np.ndarray
    delta: np.ndarray


def posterior(colour, y, error, q, lo=-.5, hi=.5, bins=16384):
    """Integrate flat intercept and slope exactly at each trial horizontal offset."""
    require(len(colour) == len(y) == len(error) == len(q) and (error > 0).all() and
            np.isfinite([lo, hi]).all() and lo < hi and 64 <= bins <= 65536, "posterior domain")
    w = error**-2
    z = (np.arange(bins)+.5)*(hi-lo)/bins + lo

    def centre(v):
        return v-np.average(v, weights=w)

    x, u, v = map(centre, (colour, q.astype(float), y))
    require(np.linalg.matrix_rank(np.column_stack((x, u))) == 2, "colour and filter confounded")
    sxx = (x*w)@x+2*z*((x*w)@u)+z**2*((u*w)@u)
    require(sxx.min() > 0, "singular conditional slope")
    b = ((x*w)@v+z*((u*w)@v))/sxx
    logw = .5*(b*b*sxx-np.log(sxx))
    prob = np.exp(logw-logw.max())
    prob /= prob.sum()
    # The centres represent intervals of constant probability density.
    pct = [.16, .5, .84]
    offset = np.interp(pct, np.r_[0., np.cumsum(prob)], np.linspace(lo, hi, bins+1))
    root = np.sqrt(sxx)
    low, high = (b-10/root).min(), (b+10/root).max()
    slope = [brentq(lambda trial: np.sum(ndtr((trial-b)*root)*prob)-p, low, high) for p in pct]
    return Posterior(np.array(slope), offset)


def difference(n, anchor_s):
    require(n > 0 and len(anchor_s) > 0 and (anchor_s > 0).all(), "anchor errors")
    w = anchor_s**-2
    return np.column_stack((np.eye(n), -np.tile(w/w.sum(), (n, 1))))


def sep_distance(m, k, q, s, n):
    result = np.zeros(n)
    for i, b in enumerate((-.889, -.944)):
        anchors = np.where(q[n:] == i)[0]+n
        h = np.where(q[:n] == i)[0]
        require(len(anchors) and len(h), "missing band reference")
        standardized = m-b*k
        zero = np.average(standardized[anchors], weights=s[anchors]**-2)
        result[h] = 29.397+standardized[h]-zero
    return result


def display(rows):
    def entry(z):
        if not isinstance(z, (float, np.floating)):
            return z
        return f"{z:.8f}" if np.isfinite(z) else ""
    return [{k: entry(v) for k, v in r.items()} for r in rows]


def table5(points, medians, z, archive, printed_m, mu, h21, final, out):
    n = len(HOSTS)
    k, y, s, plotted = points.T
    beta, _, offset = medians
    j = FIELDS.index("N5643")
    trial_mu = mu.copy()
    trial_mu[j] = h21
    m = y+trial_mu
    require(max(abs(m-printed_m)) < .0005, "trial apparent magnitudes outside Table 2 rounding")
    d = difference(n, s[n:])
    # Separate and homogenized distances and their two colour-error terms, all in mag.
    printed = np.array([[final[h][i] for i in (1, 2, 5, 6)] for h in HOSTS], float)
    results = {}
    for name, q in (("archive", archive), ("plotted", plotted.astype(bool))):
        sep = sep_distance(m, k, q, s, n)
        colour = k+offset*q
        hom = 29.397+d@(m-beta*colour)
        sep_err = np.zeros(n)
        for group, se in ((~q[:n], .281), (q[:n], .148)):
            c = k[:n][group]
            sep_err[group] = se*abs(c-c.mean())
        hom_err = .206*abs(colour[:n]-colour[:n].mean())
        diff = np.column_stack((sep, hom, sep_err, hom_err))-printed
        if name == "archive":
            require(np.max(abs(diff)) < .0005, "archive reconstruction outside Table 5 rounding")
        else:
            np.testing.assert_array_equal(abs(diff[:, :2]) >= .0005,
                                          np.repeat((q != archive)[:n, None], 2, axis=1))
        for label, delta in zip(("sep", "hom", "s_col_sep", "s_col_hom"), diff.T, strict=True):
            results[f"{name}_{label}_mmag"] = 1000*delta
    alt = 29.397+d@(m+.880*(k+.080*archive))-printed[:, 1]
    np.testing.assert_allclose(alt, trial_mu[:n]-z-printed[:, 1], atol=1.e-8, rtol=0)
    require(min(abs(alt)) > .005, "Figure 16 comparison with Table 5")
    results["fig16_hom_mmag"] = 1000*alt
    printed_slope = 29.397+d@(m+.863*(k+.042*archive))-printed[:, 1]
    require(max(abs(printed_slope)) < .0005, "Table 3 rounded calibration vs Table 5")
    for ext, matches in ((mu, False), (trial_mu, True)):
        value = 29.397+d[j]@(y+ext-beta*(k+offset*archive))
        require((abs(value-printed[j, 1]) < .0005) == matches, "N5643 external distance propagation")
        print(f"N5643 external {ext[j]:.8f} gives homogenized {value:.8f} mag")
    plus = 29.397+d@(printed_m+beta*(k+offset*archive))-printed[:, 1]
    results["plus_hom_mmag"] = 1000*plus
    rms = np.sqrt(np.mean((z-(printed[:, 1]-trial_mu[:n]))**2))
    print(f"Figure 16 vs Table 5 minus external RMS {rms:.8f} mag. "
          f"Figure 16 calibration minus Table 5 [{min(alt):+.7f}, {max(alt):+.7f}] mag")
    rows = [dict(host=h, trial_ext=trial_mu[i], trial_m=m[i], **{a: v[i] for a, v in results.items()})
            for i, h in enumerate(HOSTS)]
    evidence("table5_check.csv", display(rows), out)


def fit_results(k, y, sigma, use, filt, d, w, eps, shifts, label):
    n = len(w)
    x = np.column_stack((np.ones(len(k)), k, use))
    applied = d@np.column_stack((np.ones(len(k)), k, filt))
    theta, b, chi, sd_sample = linear(x, y, sigma)
    r = applied@b
    np.testing.assert_allclose(r.sum(1), 0., atol=1e-12)
    projection = w@r
    separate = colour_groups(k, y, sigma, use)
    names = ("beta356", "chi356", "sd_sample356", "beta444", "chi444", "sd_sample444")
    first = dict(group=label, **dict(zip(names, separate, strict=True)))
    first.update(pivot356=k[:n][~use[:n]].mean(), pivot444=k[:n][use[:n]].mean(),
                 beta=theta[1], gamma=theta[2], chi=chi, sd_sample=sd_sample,
                 ext10=-projection[:n].sum(), anchor3=-projection[n:].sum(),
                 ext_C=-projection@eps, ext_814=-projection[:n]@(1-eps[:n]),
                 response=1-projection@eps)
    rows = [dict(group=label, source=h, mean=projection[j],
                 **dict(zip(HOSTS, r[:, j], strict=True))) for j, h in enumerate(FIELDS)]
    print(f"{label} fit β={theta[1]:.6f}, γ={theta[2]:.6f}, differential response {first['response']:.6f}")
    dc, dt = shifts
    shift = dc-dt
    # Unchanged anchors. Holding F814W fixed removes its contribution to the host external distance.
    fixed_814 = np.zeros_like(eps)
    fixed_814[:n] = dt-eps[:n]*dc
    cases = (("plus", .001, -.001*eps), ("minus", -.001, .001*eps), ("fixed_x", shift, -shift*eps),
             ("reverse", -shift, shift*eps), ("fixed_814", shift, fixed_814))
    comparisons, hosts = [], []
    for lo, hi in ((-.5, .5), (-.15, .20), (-1., 1.), (0., .5)):
        p = posterior(k, y, sigma, use, lo, hi)
        coarse = posterior(k, y, sigma, use, lo, hi, bins=8192)
        np.testing.assert_allclose([p.beta, p.delta], [coarse.beta, coarse.delta], rtol=0, atol=1.e-6)
        row = dict(group=label, lower=lo, upper=hi, beta16=p.beta[0], beta50=p.beta[1], beta84=p.beta[2],
                   delta16=p.delta[0], delta50=p.delta[1], delta84=p.delta[2])
        pivot = k[:n]+filt[:n]*p.delta[1]
        a = p.beta[1]*(k+p.delta[1]*use)
        residual = y-a-np.average(y-a, weights=sigma**-2)
        row.update(pivot=pivot.mean(), chi=np.sum((residual/sigma)**2), sd_population=np.std(residual),
                   sd_sample=np.std(residual, ddof=1),
                   term=p.beta[1]*(w@d@(k+p.delta[1]*filt)))
        original = p.beta[1]*(d@(k+p.delta[1]*filt))
        for key, t, dy in cases:
            varied = posterior(k, y+dy, sigma, use, lo, hi)
            if key in ("fixed_x", "reverse", "fixed_814"):
                check = posterior(k, y+dy, sigma, use, lo, hi, bins=8192)
                np.testing.assert_allclose([varied.beta, varied.delta], [check.beta, check.delta],
                                           atol=1.e-6, rtol=0)
            changed = varied.beta[1]*(d@(k+varied.delta[1]*filt))
            adjustment = t+changed-original
            row[key] = w@adjustment
            if key == "reverse":
                row.update(reverse_beta=varied.beta[1], reverse_delta=varied.delta[1])
            if key == "fixed_x":
                row.update(shifted_beta=varied.beta[1], shifted_delta=varied.delta[1])
                if lo == -.5:
                    for i, h in enumerate(HOSTS):
                        hosts.append(dict(group=label, host=h, weight=w[i], baseline_term=original[i],
                                          refit_term=changed[i], input_change=t, output_change=adjustment[i],
                                          slope_response=1-r[i]@eps))
        row["response"] = (row["plus"]-row["minus"])/.002
        comparisons.append(row)
    return first, rows, comparisons, hosts, (r, eps[:n])


def recheck(raw, fields, pairs, shifts, out):
    n = len(HOSTS)
    points, products = read(raw, fields)
    k, y, err, flags = points.T
    fig = flags.astype(bool)
    filt = np.array([products[h]["LW"] == "F444W" for h in FIELDS])
    require([h for h, changed in zip(FIELDS, fig != filt, strict=True) if changed] == ["N4536", "N4639"],
            "unexpected filter grouping")
    identify(k, y, err, fig, "SVG")
    native, red, z = calibration_figures.recheck(raw, fields, points, filt, out)
    m, s = [np.array([float(r[a]) for r in fields]) for a in ("m115", "s_tip")]
    papers, _ = r22_table6(raw)
    _, _, final, merged, _ = read_tables(raw)
    mu, sem, eps, ceph, ec = external(papers, merged)
    r, mean, median, sd, limits = compare_external(ceph, ec, merged)
    np.testing.assert_allclose(r, [.113, .019, -.065, -.144, -.122, .089], atol=1.e-12, rtol=0)
    print(f"R22 Table 6a minus F814W: weighted mean {mean:.8f}, median {median:.6f}, "
          f"population SD {sd:.8f}, median rounding interval {limits} mag")
    implied = np.sqrt(sem**2+s**2-err**2)
    require("NGC 5643, we find µ0 = 30.48 ± 0.03(stat) ± 0.07(sys)" in page(raw/"H21.pdf", 1),
            "H21 error split")
    j = FIELDS.index("N5643")
    h21 = np.average([ceph[j], 30.48], weights=[ec[j]**-2, 1/(.03**2+.07**2)])
    print(f"N5643 external modulus with H21 quadrature {h21:.7f} vs read off {m[j]-y[j]:.7f}")
    table5(native, red, z, filt, m, mu, h21, final, out)
    d = difference(n, s[n:])
    sep = sep_distance(m, k, filt, err, n)
    alt = sep_distance(m, k, fig, err, n)
    print(f"External modulus residuals (mmag) {np.round(1000*(m-y-mu), 3)}")
    rows = []
    for i, h in enumerate(FIELDS):
        entry = dict(field=h, LW=fields[i]["LW"], observation=products[h]["observation"],
                     plotted_LW="F444W" if fig[i] else "F356W", colour=k[i], M115=y[i], s_bar=err[i],
                     inferred_ext=m[i]-y[i], C_R22a=ceph[i], sC_R22a=ec[i], eps=eps[i], merged=mu[i],
                     sigma_merged=sem[i], residual=m[i]-y[i]-mu[i], implied_removal=implied[i],
                     sep_print="", sep_archive="", sep_figure="")
        if i < n:
            entry.update(sep_print=final[h][1], sep_archive=sep[i], sep_figure=alt[i])
        rows.append(entry)
    evidence("calibration_points.csv", display(rows), out)
    w = np.array([1/(float(r["a"])**2+float(r["b"])**2) for r in pairs])
    w /= w.sum()
    fits, responses, medians, hosts = [], [], [], []
    feedback = {}
    for label, selection in (("plotted", fig), ("archive", filt)):
        summary, load, post, changes, feedback[label] = fit_results(k, y, err, selection, filt, d, w,
                                                                  eps, shifts, label)
        fits.append(summary)
        responses.extend(load)
        medians.extend(post)
        hosts.extend(changes)
    print(f"Paired mean change with archive groups, first prior: {medians[4]['term']-medians[0]['term']:+.7f} mag")
    for filename, records in (("calibration_fits", fits), ("colour_response", responses),
                              ("colour_posterior", medians), ("colour_transfer", hosts)):
        evidence(filename+".csv", display(records), out)
    return feedback
