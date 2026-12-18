"""Test a change of sign of q with within-catalogue differences and radial ratios."""

from itertools import product

import numpy as np
from scipy.optimize import brentq
from scipy.special import exprel
from scipy.stats import norm

from joint import Bench
from releases import DH, options, pick, write

BREAKS = (0.51, 0.706, 0.934)
STARTS = (0.023, 0.1)
RULES = {
    "des": ("all", "step", "survey", "only"),
    "pp": ("all", "survey"),
    "hoyt": ("all", "survey"),
    "union15": ("all",),
    "union17": ("all",),
    "union18": ("all",),
}
NAMES = ("official", "expanded")
MAG = 5 / np.log(10)
TAIL = 0.00269979606326019


def primitive(t, q):
    return t * exprel(-q * t)


def weights(sn, sd, lo, hi, rule):
    use = (sn.z >= lo) & (sn.z <= hi) & (~sn.cal)
    if rule == "only":
        use &= sn.survey == 10
    group = {
        "all": np.zeros(len(sn.z), int),
        "survey": sn.survey,
        "step": sn.step.astype(int),
        "only": sn.survey,
    }[rule]
    return centered(sn.z, sd, use, group), group


def centered(z, sd, use, group):
    t = np.log1p(z)
    w = np.zeros_like(t)
    tags = np.unique(group[use])
    for tag in tags:
        index = np.flatnonzero(use & (group == tag))
        if len(index) < 2:
            continue
        raw = 1 / sd[index] ** 2
        coeff = raw * (t[index] - np.average(t[index], weights=raw))
        coeff[np.argmax(abs(coeff))] -= sum(coeff)
        if np.min(np.cumsum(coeff[np.argsort(t[index])][::-1])) < -1.0e-8:
            raise ValueError("bad order")
        w[index] = coeff
    if w.max() <= 0:
        raise ValueError("no contrast")
    w /= w[w > 0].sum()
    if max(abs(w[group == tag].sum()) for tag in tags) > 1.0e-12:
        raise ValueError("offset")
    return w


def candles(b):
    for name, modes in RULES.items():
        sn = b.sn[name]
        # W C W^t = I. Do not invert a sub-block of the precision.
        inv = np.linalg.inv(sn.W)
        sd = np.linalg.norm(inv, axis=1)
        for lo, hi, rule in product(STARTS, BREAKS, modes):
            w, labels = weights(sn, sd, lo, hi, rule)
            idx = np.flatnonzero(w)
            sigma = np.linalg.norm(w @ inv)
            if abs(np.linalg.norm(np.linalg.solve(sn.W.T, w)) - sigma) > 1.0e-9:
                raise ValueError("projection")
            yield [name, rule, lo, hi], sn, idx, labels[idx], w[idx], sigma


def radial(b):
    for name in NAMES:
        for lo in BREAKS:
            if name == "expanded" and lo == 0.934:
                continue
            d = b.blocks[name]
            for hi in (1.49, 2.33) if name == "expanded" else (1.484, 2.33):
                g = pick(d, (lo, DH), (hi, DH))
                yield [name, lo, hi], g.y, g.cov


def crossing(r, crit):
    return brentq(lambda q: r(q) - crit, -10, 10)


def run(b):
    sn = list(candles(b))
    bao = list(radial(b))
    # Union bound for the displayed finite list only. No independence across the list.
    num = len(sn) + 2 * len(bao)
    levels = [("family95", norm.isf(0.05 / num)), ("family9973", norm.isf(TAIL / num))]
    rows, members, high = [], [], []
    for key, s, idx, groups, w, sigma in sn:
        t = np.log1p(s.z[idx])
        mag = s.y[idx] - MAG * np.log1p(s.hel[idx])

        def score(q, t=t, mag=mag, w=w, sigma=sigma):
            return (w @ (mag - MAG * np.log(primitive(t, q)))) / sigma

        delta = score(0) * sigma
        span = w @ t
        drift = sum(abs(w[s.survey[idx] == g].sum()) for g in set(s.survey[idx]))
        if span <= 0:
            raise ValueError("timing")
        for idx0, label, weight in zip(idx, groups, w, strict=True):
            members.append(
                [
                    *key,
                    int(idx0),
                    str(s.cid[idx0]),
                    int(s.survey[idx0]),
                    int(label),
                    format(s.z[idx0], ".17g"),
                    format(s.hel[idx0], ".17g"),
                    format(s.y[idx0], ".17g"),
                    format(weight, ".17g"),
                ]
            )
        for lab, crit in levels:
            excess = delta - crit * sigma
            rows.append(
                [
                    *key,
                    len(idx),
                    len(np.unique(groups)),
                    drift,
                    span,
                    delta,
                    sigma,
                    delta / sigma,
                    lab,
                    num,
                    crit,
                    crossing(score, crit),
                    excess,
                    excess / span,
                ]
            )
    for key, y, cov in bao:
        _, lo, hi = key
        x1, x2 = 1 + lo, 1 + hi
        dt = np.log(x2 / x1)
        m, n = y * np.array([x1, x2])
        s, u = np.sqrt(np.diag(cov)) * np.array([x1, x2])
        for assumption, rho in [
            ("panel", cov[0, 1] / np.sqrt(cov[0, 0] * cov[1, 1])),
            ("unknown", -1.0),
        ]:

            def stat(q, dt=dt, m=m, n=n, s=s, u=u, rho=rho):
                a = np.exp(-q * dt)
                return (a * m - n) / np.sqrt((a * s) ** 2 + u * u - 2 * rho * a * s * u)

            for lab, crit in levels:
                nonzero = m - n - crit * np.sqrt(s * s + u * u - 2 * rho * s * u)
                high.append(
                    [
                        *key,
                        assumption,
                        m,
                        s,
                        n,
                        u,
                        rho,
                        np.log(m / n) / dt,
                        stat(0),
                        lab,
                        num,
                        crit,
                        crossing(stat, crit),
                        nonzero,
                    ]
                )
    write(
        b.args.out / "acceleration.csv",
        "sample nuisance low high rows groups survey_l1 delta_t contrast sigma Z level count cutoff q_upper excess drift_per_t",
        rows,
    )
    write(
        b.args.out / "acceleration_weights.csv",
        "sample nuisance low high row id survey group z hel magnitude weight",
        members,
    )
    write(
        b.args.out / "deceleration.csv",
        "sample low high covariance left sigma_left right sigma_right rho qbar Z level count cutoff q_lower excess",
        high,
    )
    print(len(sn), len(bao), num)
    for r in rows:
        if r[0] == "des" and r[3] == 0.706 and r[11] == "family9973":
            print(r[:4], *np.round([r[8], r[9], r[10], r[14], r[15]], 5))
    for r in high:
        if r[1] == 0.706 and r[11] == "family9973":
            print(r[:4], *np.round([r[9], r[10], r[14]], 5))


if __name__ == "__main__":
    run(Bench(options()))
