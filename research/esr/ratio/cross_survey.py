"""One amplitude for all geometry diagnostics. Intersect allowed sets, never add their scores."""

from collections import Counter
from itertools import pairwise

import numpy as np
from scipy.stats import chi2

from checks import points
from geometry import calc, scaled
from heritage import BOSS_H, FIDS, PROFILES, SPEED, Profiles, Z, surveys
from joint import MAIN, Bench, ratio
from predictions import TAIL
from releases import FOCUS, join, options, write
from reserve import NONE
from supplement import recovered
from tracers import tomographic

TRAINING = (NONE, "sdss", "desi1", "expanded", "chain_expanded")
INVERSE = {"boss", "boss_plus", "dr14"}
FREE = ["smooth", "combined"]
FOREGROUND = (*FOCUS, "p1_48", "b2_05_13", "b2_10_26", "b2_10_a", "b2_12_c")
WHOLE = [(0.0, np.inf)]


def join_intervals(a):
    out = []
    for l, h in sorted(a):
        if h < l:
            continue
        if out and l <= out[-1][1]:
            out[-1] = (out[-1][0], max(h, out[-1][1]))
        else:
            out.append((l, h))
    return out


def intersect(a, b):
    return join_intervals((max(l, x), min(h, y)) for l, h in a for x, y in b)


def piecewise(x, y, cut):
    # Interpolate the original released variable, which for ELG is likelihood.
    v = y - cut
    roots = []
    for j in np.flatnonzero(v[1:] * v[:-1] < 0):
        roots.append(x[j] - v[j] * (x[j + 1] - x[j]) / (v[j + 1] - v[j]))
    z = sorted([x[0], *x[v == 0], *roots, x[-1]])
    return join_intervals(
        (l, h) for l, h in pairwise(z) if np.interp((l + h) / 2, x, v) <= 0
    )


def ray(grid, p, q):
    xs, ys = grid.grid
    l, h = max(xs[0] / p, ys[0] / q), min(xs[-1] / p, ys[-1] / q)
    if h <= l:
        return [], []
    x = np.unique(np.clip(np.r_[xs / p, ys / q], l, h))
    # Within one cell a bilinear function on a ray is quadratic.
    mids = (x[:-1] + x[1:]) / 2
    t = np.r_[x, mids]
    y = (
        grid(np.c_[np.clip(p * t, xs[0], xs[-1]), np.clip(q * t, ys[0], ys[-1])])
        - 9654.560978814961
        - 6.398435156291912
    )
    left, right, mid = y[: len(x) - 1], y[1 : len(x)], y[len(x) :]
    a = 2 * (left + right - 2 * mid)
    b = right - left - a
    ranges = []
    for j, (lo, hi) in enumerate(pairwise(x)):
        C = left[j]
        A, B = a[j], b[j]
        if min(C, right[j], mid[j]) > 0 and (A <= 0 or B >= 0 or B <= -2 * A):
            continue
        roots = [
            v.real
            for v in np.roots([A, B, C])
            if abs(v.imag) <= 1.0e-9 and 0 < v.real < 1
        ]
        for u, v in pairwise([0.0, *sorted(roots), 1.0]):
            m = (u + v) / 2
            if (A * m + B) * m + C <= 0:
                ranges.append((lo + (hi - lo) * u, lo + (hi - lo) * v))
    return [(l, h)], join_intervals(ranges)


class Domains:
    def __init__(self, args):
        self.profiles = Profiles(args)
        m, e = self.profiles.mgs, self.profiles.elg
        self.mgs = piecewise(m.grid, m.values, 4.0)
        self.elg = piecewise(e.grid, -e.values, -np.exp(-2.0))

    def intervals(self, r, I):
        dv = np.cbrt(Z * I**2 * r)
        base = 1.027369826 / dv[0]

        def six(q):
            return [(base / (0.336 + 0.015 * q), base / (0.336 - 0.015 * q))]

        yield "sixdf", six(np.sqrt(5.6)), six(2.0)
        for tag, line, c, regions in [
            ("mgs", self.profiles.mgs, dv[1] * 148.69 / 638.95, self.mgs),
            ("elg", self.profiles.elg, dv[2], self.elg),
        ]:
            yield (
                tag,
                [(line.grid[0] / c, line.grid[-1] / c)],
                [(l / c, h / c) for l, h in regions],
            )
        yield (
            "lya",
            *ray(self.profiles.lya, r[3] / 8.60106090298697, I[3] / 39.2035356790606),
        )


def panels(b):
    dr1, low, bao, joint = surveys(b.args)
    return {
        "low": low,
        "sdss": join(low, b.blocks["dr16_bao"]),
        "plus": join(low, b.blocks["dr16_plus"]),
        "dr1": dr1,
        **{
            k: b.blocks[k]
            for k in (
                "dr1_fs",
                "dr1_fs_bao",
                "official",
                "unified",
                "narrow",
                "expanded",
                "narrow_split",
            )
        },
        "chain": join(
            b.d.subset(b.d.z < 0.8),
            recovered(b.args.out),
            b.forests["full"],
            b.angular["des_mask"],
        ),
        **{k: b.forests[k] for k in FREE},
        **b.angular,
        "boss": bao,
        "boss_plus": joint,
        "dr14": tomographic(b.args),
    }


def terms(k, g, r, I):
    if k in INVERSE:
        mask = g.role == ("H_scaled" if k == "dr14" else BOSS_H)
        u = I / (1 + g.z) if k == "dr14" else I
        p = FIDS * (~mask) * u
        q = SPEED * mask / (FIDS * r)
        y = g.y
    else:
        raw = calc(g, r, I)
        j = scaled(g)
        p = j * raw
        q = np.zeros_like(p)
        y = g.y - (~j) * raw
    return g.W @ p, g.W @ q, g.W @ y


def limits(p, q, y, k):
    vv = p @ p
    if not np.any(q):
        if vv == 0:
            d = y @ y
            return None, d, (WHOLE if d <= k else [])
        a = (p @ y) / vv
        v = a * p - y
        d = v @ v
        if a <= 0:
            raise ValueError("scale")
        if d > k:
            return a, d, []
        width = np.sqrt((k - d) / vv)
        return a, d, [(max(0.0, a - width), a + width)]

    def roots(poly):
        return sorted(
            v.real for v in np.roots(poly) if abs(v.imag) < 1.0e-7 and v.real > 0
        )

    def loss(a):
        v = a * p + q / a - y
        return v @ v

    best, scale = min((loss(u), u) for u in roots([vv, -p @ y, 0, q @ y, -q @ q]))
    if best > k:
        return scale, best, []
    intersections = roots(
        [vv, -2 * (p @ y), y @ y + 2 * (p @ q) - k, -2 * (q @ y), q @ q]
    )
    if (
        len(intersections) % 2
        or not intersections
        or max(abs(loss(a) - k) for a in intersections) > 1e-5
    ):
        raise ValueError(("inverse interval", intersections, best))
    return scale, best, list(zip(intersections[::2], intersections[1::2], strict=True))


def run(b):
    obs = panels(b)
    grids = Domains(b.args)
    zz = np.concatenate([g.z for g in obs.values()] + [Z])
    z, idx = np.unique(zz, return_inverse=True)
    start = 0
    masks = {}
    cuts = {k: chi2.isf(TAIL, len(g.z)) for k, g in obs.items()}
    for k, g in obs.items():
        masks[k] = idx[start : start + len(g.z)]
        start += len(g.z)
    boundary = idx[start:]
    summary, detail, reference = [], [], []
    for tag in TRAINING:
        for s in MAIN:
            data = points(b.args.out, s, tag)
            counts = Counter()
            costs = {}
            for k, pt in data.items():
                R, D = pt.values(z)
                live = WHOLE
                scores = {}
                params = {}
                failures = []
                for name, g in obs.items():
                    take = masks[name]
                    par = terms(name, g, R[take], D[take])
                    a, d, region = limits(*par, cuts[name])
                    scores[name] = d
                    params[name] = par
                    if not region:
                        failures.append(name)
                    live = intersect(live, region)
                    if k in FOREGROUND:
                        detail.append(
                            [
                                s,
                                tag,
                                k,
                                name,
                                len(g.z),
                                cuts[name],
                                a if a else "",
                                d,
                                *(region[0] if region and a is not None else ("", "")),
                                len(region),
                            ]
                        )
                domains, allowed = live, live
                ri, di = R[boundary], D[boundary]
                if live:
                    for name, valid, accept in grids.intervals(ri, di):
                        domains = intersect(domains, valid)
                        allowed = intersect(allowed, accept)
                if failures:
                    verdict = "shape"
                elif not live:
                    verdict = "scale"
                elif not allowed:
                    verdict = (
                        "off_grid"
                        if not domains
                        else "limited"
                        if domains != live
                        else "grid_conflict"
                    )
                else:
                    verdict = "witness"
                counts[verdict] += 1
                lo, hi = (
                    max(allowed, key=lambda v: v[1] - v[0]) if allowed else ("", "")
                )
                avg = (lo + hi) / 2 if allowed else ""
                old = pt.amp
                if old is None:
                    old = limits(*params["low"], cuts["low"])[0]

                def audit(A, params=params, ri=ri, di=di):
                    missing = []
                    for name, (p, q, y) in params.items():
                        res = p * A + q / A - y
                        if res @ res > cuts[name] + 1e-7:
                            missing.append(name)
                    for name, (_, _, v, cut) in zip(
                        PROFILES, grids.profiles.evaluate(A, ri, di), strict=True
                    ):
                        if not np.isfinite(v):
                            missing.append(name + "_open")
                        elif v > cut + 1e-7:
                            missing.append(name)
                    return missing

                if allowed and audit(avg):
                    raise ValueError((s, tag, k, avg, audit(avg)))
                first = audit(old)
                if not first and not allowed:
                    raise ValueError("missed scale")
                costs[k] = scores
                summary.append(
                    [
                        s,
                        tag,
                        k,
                        ratio(pt.model, pt.theta),
                        verdict,
                        "|".join(failures),
                        len(live),
                        len(allowed),
                        lo,
                        hi,
                        format(avg, ".17g") if allowed else "",
                        old,
                        "|".join(first),
                    ]
                )
            print(tag, s, counts, flush=True)
            for model, cost in costs.items():
                diff = {name: v - costs["lcdm"][name] for name, v in cost.items()}

                def win(names, diff=diff):
                    return int(all(diff[name] < -1.0e-5 for name in names))

                reference.append(
                    [
                        s,
                        tag,
                        model,
                        win(("sdss", "plus", "dr1")),
                        win(("sdss", "dr1", "official", "expanded")),
                        win(diff),
                        *diff.values(),
                    ]
                )
    fields = "sample training model R status fail n_gaussian n_allowed low high shared original original_fail"
    write(b.args.out / "shared.csv", fields, summary)
    write(
        b.args.out / "shared_focus.csv",
        fields,
        [v for v in summary if v[2] in FOREGROUND],
    )
    write(
        b.args.out / "shared_limits.csv",
        "sample training model group n cut fitted minimum low high pieces",
        detail,
    )
    write(
        b.args.out / "relative.csv",
        "sample training model earlier representative all " + " ".join(obs),
        reference,
    )


if __name__ == "__main__":
    run(Bench(options()))
