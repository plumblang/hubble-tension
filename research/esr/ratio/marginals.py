"""Log-rate bounds from marginal error bars, without specifying cross-survey covariance."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import linprog
from scipy.stats import norm

from joint import Bench
from releases import DH, TARGET, options, write

# isort: split
import itertools

from clock_review import PARENTS, numbers


@dataclass(frozen=True)
class Rate:
    name: str
    scale: str
    z: float
    value: float
    sigma: float


def components(b):
    cc = b.study.cc
    t, _ = numbers()
    samples = {
        "cc15": [
            Rate(f"cc_{z}", "", z, v, e)
            for z, v, e in zip(cc.z, cc.y, np.sqrt(np.diag(cc.cov)), strict=True)
        ],
        "table": [
            Rate(f"{k}_{z}", "", z, v, e)
            for k, (z, v, e) in zip(PARENTS, t, strict=True)
        ],
    }
    samples["leave_simon"] = [
        d for d in samples["table"] if not d.name.startswith("simon")
    ]
    for key in ("official", "narrow", "expanded", "dr16_bao", "dr16_plus"):
        g = b.blocks[key]
        h = g.subset(g.role == DH)
        samples[key] = [
            Rate(f"{key}_{z}", key, z, v, e)
            for z, v, e in zip(h.z, h.y, np.sqrt(np.diag(h.cov)), strict=True)
        ]
    samples["pair"] = [x for x in samples["narrow"] if x.z in (0.706, 1.49)]
    return samples


def optimize(data, width, slopes, shared=True, drift=0.0):
    """Each interval in raw units gives two linear inequalities in log H and log B."""

    def scale(d):
        return "all" if shared and d.scale else d.scale

    z = np.unique(np.r_[TARGET, [d.z for d in data]])
    keys = sorted({scale(d) for d in data if d.scale})
    eye = np.eye(len(z) + len(keys))
    at = dict(zip(z, eye[: len(z)], strict=True))
    unit = dict(zip(keys, eye[len(z) :], strict=True))
    bounded = []
    for d in data:
        # log m=log(B)-log H for a ruler. Allow exp(+-drift) multiplicative transfer per datum.
        vec = unit[scale(d)] - at[d.z] if d.scale else at[d.z]
        err = drift if d.scale else 0.0
        lo, hi = d.value - d.sigma * width, d.value + d.sigma * width
        if lo > 0:
            bounded.append((-vec, -np.log(lo) + err, d.name + "_low"))
        bounded.append((vec, np.log(hi) + err, d.name + "_high"))
    for a, c in itertools.pairwise(z):
        d = np.log((1 + c) / (1 + a))
        bounded.append((at[a] - at[c], -slopes[0] * d, f"smin_{a}_{c}"))
        bounded.append((at[c] - at[a], slopes[1] * d, f"smax_{a}_{c}"))
    A, rhs, names = zip(*bounded, strict=True)
    bounds = [(None, None)] * len(eye)
    if all(row.scale for row in data):
        bounds[0] = (0.0, 0.0)
    out = []
    for sign in (1, -1):
        c = sign * (at[TARGET[0]] - at[TARGET[1]])
        opt = linprog(c, A, rhs, bounds=bounds, method="highs")
        if opt.status == 2 and sign == 1:
            return []
        if not opt.success or max(A @ opt.x - rhs) > 1.0e-7:
            raise ValueError(opt.message)
        dual = opt.ineqlin.marginals
        if abs(opt.fun - rhs @ dual) > 1.0e-7:
            raise ValueError("bound certificate")
        active = [(k, v) for k, v in zip(names, dual, strict=True) if abs(v) > 1.0e-8]
        primal = [(str(loc), v) for loc, v in zip([*z, *keys], opt.x, strict=True)]
        out.append((np.exp(sign * opt.fun), active, primal))
    return out


def minimum(data, slopes):
    a, c = 0.0, 8.0
    if optimize(data, 0.0, slopes):
        return 0.0
    if not optimize(data, c, slopes):
        raise ValueError("unbounded fit radius")
    for _ in range(26):
        m = (a + c) / 2
        if optimize(data, m, slopes):
            c = m
        else:
            a = m
    return c


def run(b):
    s = components(b)
    rows, bindings, values, radii = [], [], [], []
    samples = [(k,) for k in s] + [
        ("narrow", "cc15"),
        ("expanded", "cc15"),
        ("narrow", "dr16_bao"),
        ("narrow", "dr16_plus"),
        ("narrow", "dr16_bao", "cc15"),
        ("narrow", "dr16_bao", "table"),
    ]
    for tags in samples:
        key = "+".join(tags)
        raw = [d for k in tags for d in s[k]]
        ranges = (
            [(0.0, 2.0)]
            if key not in ("table", "narrow", "expanded+cc15")
            else [(0.0, 2.0), (0.0, 1.5), (0.0, 3.0), (-1.0, 3.0)]
        )
        for slopes in ranges:
            w = minimum(raw, slopes)
            radii.append([key, len(raw), *slopes, w])
            pairs = [(True, 0.0)]
            if "dr16_bao" in tags and len(tags) > 1:
                pairs.append((False, 0.0))
            if key in ("pair", "narrow", "expanded+cc15"):
                pairs.extend((True, d) for d in [0.005, 0.01, 0.02])
            for shared, drift in pairs:
                for level, width in [
                    ("one", 1.0),
                    ("two", 2.0),
                    ("family95", norm.ppf(1 - 0.025 / len(raw))),
                ]:
                    fit = optimize(raw, width, slopes, shared, drift)
                    name = [key, *slopes, int(shared), drift, level]
                    rows.append(
                        [
                            *name,
                            len(raw),
                            width,
                            *([v[0] for v in fit] if fit else ["", ""]),
                        ]
                    )
                    for side, (_, constraints, history) in zip(
                        ["low", "high"] if fit else [], fit, strict=True
                    ):
                        bindings.extend([*name, side, k, v] for k, v in constraints)
                        values.extend([*name, side, k, v] for k, v in history)
    heading = "sample min_s max_s shared drift width "
    write(b.args.out / "marginals.csv", heading + "n multiplier lo hi", rows)
    write(b.args.out / "binding.csv", heading + "end row weight", bindings)
    write(b.args.out / "feasible.csv", heading + "end z_or_scale log_value", values)
    write(b.args.out / "radii.csv", "sample n min_s max_s widths_needed", radii)
    write(
        b.args.out / "marginal_rates.csv",
        "sample id scale z value sigma",
        [
            [k, d.name, d.scale, d.z, d.value, d.sigma]
            for k in (
                "table",
                "cc15",
                "official",
                "narrow",
                "expanded",
                "dr16_bao",
                "dr16_plus",
            )
            for d in s[k]
        ],
    )


if __name__ == "__main__":
    run(Bench(options()))
