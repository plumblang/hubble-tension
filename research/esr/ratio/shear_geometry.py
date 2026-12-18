"""Test the geometric transfer and how much source tails can move it."""

from dataclasses import dataclass

import numpy as np

from local_summary import candidates
from releases import MODELS, options, write
from shear_data import CAP, load
from shear_inputs import VECTORS
from shear_score import Contrast, prepared, remove

FOCUS = (
    "lcdm",
    "fluid",
    "p1_148",
    "b4_05_12345",
    "b5_12_123456789abc",
    "cpl",
    "exponential",
    "indexpower",
)
MODES = ("central", "thin", "surface", "raw", "plus", "minus", "broad", "narrow")


def sample(s, m, t, mode):
    planes = list(s.planes(mode))
    ok = s.valid
    grids = [x for x, _, _ in planes]
    z = np.concatenate([s.z[ok], [CAP], *grids])
    ii = m.evaluate(z, t)[1]
    if not np.all(np.isfinite(ii)) or np.min(ii) <= 0:
        raise ValueError("lens distances")
    idx = np.cumsum([np.sum(ok), 1, *map(len, grids)])
    src, lim, *ls = np.split(ii, idx[:-1])
    lenses = []
    for (x, w, _), u in zip(planes, ls, strict=True):
        if mode == "surface":
            w = w * u * (1 + x)
            w = w / sum(w)
        lenses.append((x, w, u))
    return src, lim.item(), lenses


@dataclass
class Transfer:
    # Each row maps a source response histogram into the gravitational signal.
    kernel: np.ndarray
    tail: np.ndarray
    local: np.ndarray


def efficiency(s, src, limit, lenses):
    kernel, tail, local = [], [], []
    for x, w, chi in lenses:
        j = np.searchsorted(x, s.z[s.valid], side="left")
        w0 = np.r_[0, np.cumsum(w)]
        w1 = np.r_[0, np.cumsum(w * chi)]
        if not np.all(np.diff(chi) > 0) or chi[-1] >= limit:
            raise ValueError("lensing distance order")
        g = w0[j] - w1[j] / src
        tail.append(w1[-1] / limit)
        kernel.append(np.r_[g, np.full(np.sum(~s.valid), w0[-1] - tail[-1])])
        local.append([w @ np.interp(x, s.z, u, left=0, right=0) for u in s.response])
    return Transfer(np.array(kernel), np.array(tail), np.array(local))


def transfer(s, m, t, mode="central"):
    return efficiency(s, *sample(s, m, t, mode))


def coeff(tr, s):
    return tr.kernel @ s.response.T


def ratios(g):
    return g[..., :2, 2] / g[..., :2, 3]


def extremes(tr, s):
    # t_i=I(2.5)/I(z_i) decreases from 1 to 0. Extreme vectors of the
    # bounded monotone tail are the prefixes of ones. Begin with all ones.
    v = np.cumsum(s.response[:, ~s.valid][:, ::-1], axis=1).T
    delta = np.vstack([np.zeros(4), v])
    g = coeff(tr, s) + tr.tail[None, :, None] * delta[:, None, :]
    if np.any(g[:, :2, 3] <= 0):
        raise ValueError("ratio pole")
    r = ratios(g)
    return r.min(axis=0), r.max(axis=0)


def data_blocks(d):
    return {
        name: Contrast.read(d, name)
        for name in ("small", "outer", "all", "less", "extra")
    }


def run(a):
    items = list(candidates(a))
    rows, sensitivity, multi = [], [], []
    for key in VECTORS:
        d = load(a, key)
        blocks = data_blocks(d)
        panel = blocks["small"]
        best, q = panel.profile()
        ref = {}
        for law, sample_id, k, t, _ in items:
            if k == "lcdm" and law == "continued":
                tr = transfer(d, MODELS[k], t)
                ref[sample_id] = ratios(coeff(tr, d))
        # Additional diagnostics free a common amplitude per angle and lens.
        parts = {n: prepared(d, n) for n in (3, len(d.mass))}
        for law, sample_id, k, t, _ in items:
            m = MODELS[k]
            info = [key, law, sample_id, k]
            tr = transfer(d, m, t)
            g = coeff(tr, d)
            r = ratios(g)
            lo, hi = extremes(tr, d)
            q0 = panel.evaluate(ref[sample_id])
            rows.append(
                [
                    *info,
                    *r,
                    *lo,
                    *hi,
                    *[v.evaluate(r) for v in blocks.values()],
                    panel.evaluate(r) - q,
                    panel.evaluate(r) - q0,
                ]
            )
            # These impose much more on low and overlapping source bins.
            for n, v in parts.items():
                multi.append(
                    [
                        *info,
                        n,
                        len(v[0]),
                        remove(v, g),
                        len(v[0]) * 3 // 4,
                        remove(v, g, tr.local),
                        len(v[0]) // 2,
                    ]
                )
            if k not in FOCUS:
                continue
            for mode in MODES:
                if key == "redmagic" and mode in ("broad", "narrow"):
                    continue
                z = transfer(d, m, t, mode) if mode != "central" else tr
                beta = ratios(coeff(z, d))
                lower, upper = extremes(z, d)
                sensitivity.append(
                    [
                        *info,
                        mode,
                        *beta,
                        *lower,
                        *upper,
                        panel.evaluate(beta),
                        panel.evaluate(beta) - q,
                        blocks["outer"].evaluate(beta),
                        remove(parts[3], coeff(z, d)),
                        remove(parts[3], coeff(z, d), z.local),
                    ]
                )
        print(key, best, q, flush=True)
    prefix = "selection law sample model "
    bounds = "beta1 beta2 lo1 lo2 hi1 hi2 "
    write(
        a.out / "shear_predictions.csv",
        prefix + bounds + "small outer all less extra above_free delta_lcdm",
        rows,
    )
    write(
        a.out / "shear_sensitivity.csv",
        prefix + "mode " + bounds + "small above_free outer all_sources with_overlap",
        sensitivity,
    )
    write(
        a.out / "shear_tomography.csv",
        prefix + "lenses rows cost dof with_overlap dof_overlap",
        multi,
    )


if __name__ == "__main__":
    run(options())
