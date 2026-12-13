"""Frequency and phase diagnostics for folded HST white-light photometry."""

import numpy as np

from inputs import require


def power(t, rates, periods):
    """Floating-mean harmonic with equal epoch weights. Return variance removed."""
    y = rates-rates.mean()
    total = y@y
    require(len(t) == len(y) >= 4 and total > 0 and np.all(periods > 0), "invalid time series")
    arg = 2*np.pi*t[None, :]/periods[:, None]
    c, s = np.cos(arg), np.sin(arg)
    c -= c.mean(1)[:, None]
    s -= s.mean(1)[:, None]
    cc, ss, cs = (np.sum(a*b, axis=1) for a, b in ((c, c), (s, s), (c, s)))
    yc, ys = (np.sum(a*y, axis=1) for a in (c, s))
    det = cc*ss-cs**2
    require(det.min() > 1.e-10, "singular frequency fit")
    return (ss*yc**2+cc*ys**2-2*cs*yc*ys)/(det*total)


def phase_gain(t, values, trial):
    """Fit the first ten visits, then compare the forecasts to a fitted constant."""
    freq = 2*np.pi/trial
    require(len(t) == len(values) == 16 and (trial > 0).all(), "white-light cadence")
    early, late = np.arange(len(t)) < 10, np.arange(len(t)) >= 10
    early &= np.isfinite(values)
    late &= np.isfinite(values)
    require(early.sum() >= 8 and late.sum() >= 3, "missing phase information")
    x = values[early]-values[early].mean()
    target = values[late]-values[early].mean()
    angle = t[early][None, :]*freq[:, None]
    c, s = np.cos(angle), np.sin(angle)
    c0, s0 = c.mean(1), s.mean(1)
    c -= c0[:, None]
    s -= s0[:, None]
    cc, ss, cs = (np.sum(a*b, axis=1) for a, b in ((c, c), (s, s), (c, s)))
    det = cc*ss-cs**2
    require(np.min(det) > 1.e-10 and target@target > 0, "singular phase model")
    xc, xs = (np.sum(a*x, axis=1) for a in (c, s))
    a, b = (ss*xc-cs*xs)/det, (cc*xs-cs*xc)/det
    angle = t[late][None, :]*freq[:, None]
    yhat = a[:, None]*(np.cos(angle)-c0[:, None])+b[:, None]*(np.sin(angle)-s0[:, None])
    error = np.sum((target-yhat)**2, axis=1)
    baseline = target@target
    return (baseline-error)/(baseline+error)


def frequency_grid(t):
    step = int(np.ceil((1/5-1/120)*t[-1]*64))
    return 1/np.linspace(1/120, 1/5, step+1)


def scan(times, flux, period, redshift, key, detailed):
    t = times-times[0]
    require(flux.shape == (len(period), 16) and np.all(np.diff(t) > 0), "white-light axes")
    n = np.isfinite(flux).sum(1)
    ne = np.isfinite(flux[:, :10]).sum(1)
    ok = (n >= 12) & (ne >= 8) & (n-ne >= 3)
    require(ok.any(), "insufficient white-light data")
    grid = frequency_grid(t)
    # P is the high-precision rest-frame column of the published design.
    observer = period*(1+redshift)
    profile = np.arange(-500, 1001)/50000.
    controls = np.array([1/(1+redshift), 1., 1+redshift])
    out = []
    gains, match, curves, profiles = [], [], [], []
    for i, series in enumerate(flux):
        row = dict(n=n[i], early=ne[i], late=n[i]-ne[i], eligible=int(ok[i]),
                   best=np.nan, peak=np.nan, published=np.nan, other_fraction=np.nan,
                   gain_inverse=np.nan, gain_rest=np.nan, gain_hel=np.nan)
        if ok[i]:
            use = np.isfinite(series)
            scores = power(t[use], series[use], grid)
            j = scores.argmax()
            best = grid[j]
            published = power(t[use], series[use], observer)
            off = np.delete(published, i)
            fraction = np.mean(off < published[i])
            target = np.r_[period[i]*controls, observer, period[i]*(1+profile)]
            all_gain = phase_gain(t, series, target)
            g = all_gain[3:3+len(period)]
            require(abs(g[i]-all_gain[2]) < 1.e-10, "trial axis mismatch")
            row.update(best=best, peak=scores[j], published=published[i], other_fraction=fraction,
                       gain_inverse=all_gain[0], gain_rest=all_gain[1], gain_hel=all_gain[2])
            gains.append(np.roll(g, -i))
            match.append(np.roll(abs(best/observer-1), -i))
            curves.append(all_gain[3+len(period):])
            profiles.append(power(t[use], series[use], period[i]*(1+profile)))
        out.append(row)
    delta, gain = np.array(match), np.array(gains)
    require(delta.shape == gain.shape == (ok.sum(), len(period)), "control axes")
    report = []
    split = np.arange(len(period))[ok]
    for label, selection in (("all", np.ones(len(split), bool)), ("even", split % 2 == 0), ("odd", split % 2 == 1)):
        require(selection.any(), f"empty control split {label}")
        within = (delta[selection] <= .01).sum(0)
        median = np.median(gain[selection], axis=0)
        avg = np.mean(np.array(curves)[selection], axis=0)
        coh = np.mean(np.array(profiles)[selection], axis=0)
        rows = [out[i] for i in split[selection]]
        report.append(dict(estimator=key, subset=label, n=selection.sum(), within1=within[0],
                           within2=(delta[selection, 0] <= .02).sum(), scrambled1_med=np.median(within[1:]),
                           scrambled1_max=within[1:].max(), beat90=sum(r["other_fraction"] >= .9 for r in rows),
                           power_med=np.median([r["published"] for r in rows]),
                           inv_gain_med=np.median([r["gain_inverse"] for r in rows]),
                           rest_gain_med=np.median([r["gain_rest"] for r in rows]), hel_gain_med=median[0],
                           gain_positive=(gain[selection, 0] > 0).sum(), scrambled_gain_max=median[1:].max(),
                           phase_grid_max=profile[avg.argmax()], power_grid_max=profile[coh.argmax()]))
    if detailed:
        grid_rows = [dict(z=z, mean_phase_gain=g, mean_power=p) for z, g, p in
                     zip(profile, np.mean(curves, 0), np.mean(profiles, 0), strict=True)]
        return out, report, grid_rows
    return out, report, []
