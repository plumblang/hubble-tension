"""Bound elapsed time with ordered clock / ruler pairs, no chosen H(z) or rd."""

import numpy as np
from scipy.stats import norm

from bounds import LO, HI, R
from observations import options, get_data, write, K

LOG = np.log((1 + HI) / (1 + LO))


def operators(bao):
    axis = np.eye(len(bao.z))

    def select(z, role):
        (i,) = np.flatnonzero((bao.z == z) & (bao.role == "bao." + role + "_over_r_d"))
        return axis[i]

    def upper(c):
        # The uniform measure on [c,HI] is earlier than log weight on [LO,HI].
        if not HI - c >= (1 + HI) * LOG or not c < LO:
            raise ValueError("weight order")
        return (select(R, "d_m") - select(c, "d_m") - (R - HI) * q) / (HI - c)

    q = select(R, "d_h")
    rows = [(0.295, select(0.295, "d_v") / 0.295)]
    rows += [(z, select(z, "d_h")) for z in (0.51, 0.706, 0.934, 1.321, 1.484, R)]
    return rows, q, 0.5 * (upper(1.321) + upper(1.484))


def fieller(n, d, mean, cov, z):
    # Invert the pivot for (n - r*d) dot mean. The unconstrained positive
    # denominator is guaranteed by the expanding branch, not by the estimate.
    a = (d @ mean) ** 2 - z**2 * (d @ cov @ d)
    b = (n @ mean) * (d @ mean) - z**2 * (n @ cov @ d)
    c = (n @ mean) ** 2 - z**2 * (n @ cov @ n)
    if a <= 0 or d @ mean <= 0:
        return 0.0, np.inf
    roots = (b + np.array([-1.0, 1.0]) * np.sqrt(max(0.0, b * b - a * c))) / a
    return tuple(roots)


def pair(cc, bao, lower):
    ops, q, upper = operators(bao)
    choices = []
    for i, z in enumerate(cc.z):
        if lower:
            eligible = [(t, v) for t, v in ops if t <= z]
        else:
            # D_V/z bounds v from above only. Never use it on this side.
            eligible = [(t, v) for t, v in ops[1:] if t >= z]
        if eligible:
            z_bao, operator = eligible[-1] if lower else eligible[0]
            choices.append((i, z_bao, operator))
    indices, redshifts, op = zip(*choices, strict=True)
    indices, redshifts, op = np.array(indices), np.array(redshifts), np.array(op)
    # Condition numbers only. No assertion that v scales as 1/(1+z).
    b = 1 / (1 + redshifts)
    w = 1 / (b * b * np.diag(cc.cov)[indices])
    w = w / sum(w)
    h = np.zeros(len(cc.z))
    h[indices] = w * b
    v = op / b[:, None]
    return indices, redshifts, w, b, h, v, q if lower else upper


def limits(cc, bao):
    summaries, pairs = [], []
    for lower, side in ((True, "lower"), (False, "upper")):
        idx, z, w, b, h, v, num = pair(cc, bao, lower)
        den = w @ v
        x = h @ cc.y
        dx = np.sqrt(h @ cc.cov @ h)
        ratio = (num @ bao.y) / (den @ bao.y)
        for i, j, weight, scale in zip(idx, z, w, b, strict=True):
            pairs.append([side, cc.z[i], j, scale, weight])
        for level in (0.0, 0.95):
            tail = 0.5 * (1 - level)
            gamma = norm.isf(tail * (0.5 if lower else 0.4)) if level else 0.0
            kant = 1.0
            if not lower:
                band = norm.isf(tail * 0.2 / (2 * len(set(z)))) if level else 0.0
                d = band * np.sqrt(np.diag(v @ bao.cov @ v.T))
                lo, hi = min(v @ bao.y - d), max(v @ bao.y + d)
                kant = (lo + hi) ** 2 / (4 * lo * hi) if lo > 0 else np.inf
            X = x + gamma * dx * (1 if lower else -1)
            Y = fieller(num, den, bao.y, bao.cov, gamma)[0 if lower else 1]
            if X <= 0:
                t = 0.0 if lower else np.inf
            else:
                t = K * LOG * kant * max(Y, 0.0) / X
            summaries.append(
                [side, level, len(idx), x, dx, ratio, gamma, X, Y, kant, t]
            )
    return summaries, pairs


def main():
    args = options()
    lib = get_data(args)
    cc = lib.block("cc_moresco15")
    bao = lib.block("desi_dr2_bao")
    rows, pairs = limits(cc, bao)
    write(
        args.out / "brackets.csv",
        "side nominal n X sigma_X ratio zcut X_edge ratio_edge factor Gyr",
        rows,
    )
    write(args.out / "bracket_pairs.csv", "side clock_z bao_z scale weight", pairs)
    for r in rows:
        print(*r)


if __name__ == "__main__":
    main()
