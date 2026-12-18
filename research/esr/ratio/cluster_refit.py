"""Seek one parameter vector satisfying a count-based panel and the 23 older limits."""

import numpy as np

from accommodate import FOCUS, GUARD, Bounds, band, fit
from checks import points
from cluster_fit import (
    SETS,
    Q,
    baseline,
    bilinear,
    convention,
    intersect,
    proposals,
    surfaces,
    table,
)
from joint import MAIN, Bench, MixedPool, ratio
from releases import MODELS, options, write
from reserve import NONE
from ruler_profile import Geometry


class Peaks(Bounds):
    def __init__(self, g, panel, catalog, pivot, sets=SETS):
        super().__init__(g)
        self.profiles = [catalog[k] for k in sets[panel]]
        self.n = len(self.profiles)
        self.redshifts = np.array([p.z for p in self.profiles])
        self.pool = MixedPool(np.r_[g.z, self.redshifts])
        self.fid = np.array(baseline(self.redshifts)) * pivot
        self.cuts = np.array([p.cuts[self.n] for p in self.profiles])
        self.tiles = np.stack([p.grid for p in self.profiles])
        self.labels.extend("peak_" + p.tag for p in self.profiles)
        self.labels.extend(
            p.tag + "_" + name
            for name in ("low_h", "low_m", "high_h", "high_m")
            for p in self.profiles
        )

    def rays(self, m, t):
        d = np.array(m.evaluate(self.redshifts, t)) / self.fid
        common = [(0.0, np.inf)]
        for profile, u, v in zip(self.profiles, *d, strict=True):
            common = intersect(common, profile.allowed(u, v, self.n))
        return common

    def scores(self, x, eval_shape):
        n, a = self.n, x[-1]
        vals = eval_shape(x[:-1])
        slack, J = super().scores(x, lambda _: tuple(v[:-n] for v in vals))
        r, d, dr, dd = [v[-n:] for v in vals]
        point = np.array([r, d]) * a / self.fid
        derivative = np.vstack([np.c_[a * dr, r], np.c_[a * dd, d]])
        derivative /= self.fid.ravel()[:, None]
        # Analytic partials of the local interpolant. Limit extrapolation by
        # independent constraints on each coordinate and zero gradient outside.
        c = np.clip(point, Q[0], Q[-1])
        left = (np.searchsorted(Q, c, side="right") - 1).clip(0, len(Q) - 2)
        i, j = left
        u, v = 200 * (c - Q[left])
        idx = np.arange(n)
        ll, hl, lh, hh = [
            self.tiles[idx, i + di, j + dj]
            for di, dj in [(0, 0), (1, 0), (0, 1), (1, 1)]
        ]
        low = ll + v * (lh - ll)
        high = hl + v * (hh - hl)
        loss = low + u * (high - low)
        grad = np.array([high - low, (1 - u) * (lh - ll) + u * (hh - hl)])
        grad *= 200 * (c == point)
        dloss = grad[0, :, None] * derivative[:n] + grad[1, :, None] * derivative[n:]
        return (
            np.r_[
                slack, 1 - loss / self.cuts, point.ravel() - Q[0], Q[-1] - point.ravel()
            ],
            np.vstack([J, -dloss / self.cuts[:, None], derivative, -derivative]),
        )

    def confirm(self, m, x, slack):
        super().confirm(m, x, slack)
        if not any(l < x[-1] < h for l, h in self.rays(m, x[:-1])):
            raise ValueError("common scale missing in peak contour")
        rows = self.anchors(m, x[:-1], x[-1])
        for j, row in enumerate(rows):
            if (
                not 0 <= row[-1] < row[-2]
                or abs(1 - row[-1] / row[-2] - slack[-5 * self.n + j]) > 1e-7
            ):
                raise ValueError("peak interpolation")

    def anchors(self, m, t, a):
        d = a * np.array(m.evaluate(self.redshifts, t)) / self.fid
        return [
            [p.tag, a, u, v, p.cuts[self.n], bilinear(p.grid, u, v)]
            for p, u, v in zip(self.profiles, *d, strict=True)
        ]


def overlap(box, out, sample, panel):
    old = {
        row["model"]: row
        for row in table(out / "shared.csv")
        if row["sample"] == sample
        and row["training"] == NONE
        and row["status"] == "witness"
    }
    for tag, k, m, t, A in proposals(out, sample):
        if A is None and k not in old:
            continue
        prev = box.g.allowed(m, t)[2]
        peaks = box.rays(m, t)
        joint = intersect(prev, peaks)
        if not prev or (A is not None and not any(l <= A <= h for l, h in prev)):
            raise ValueError("previous witness missing")
        state = "witness" if joint else ("disjoint" if peaks else "no_peak_scale")
        yield [
            panel,
            sample,
            tag,
            k,
            state,
            len(prev),
            len(peaks),
            len(joint),
            *(band(joint) if joint else ["", ""]),
        ]


def run(b, *, sets=SETS, profiles=surfaces, prefix="cluster", seeds=()):
    args = b.args
    conv = convention(args)[2][2]
    catalog = {p.tag: p for p in profiles(args.out)}
    geom = Geometry(b)
    reports, rows, anchors = [], [], []
    for panel in sets:
        box = Peaks(geom, panel, catalog, conv, sets)
        for s in MAIN:
            reports.extend(overlap(box, args.out, s, panel))
            p = b.panel(s, NONE)
            data = {
                tag: points(args.out, s, tag)
                for tag in [NONE, "expanded", "chain_expanded", "sdss", "desi1"]
            }
            oldfit = {
                k: (t, a) for _, k, _, t, a in proposals(args.out, s) if a is not None
            }
            for k in FOCUS:
                m = MODELS[k]
                o, a = oldfit[k]
                old = p.result(m, o)
                origin = p.result(m, data[NONE][k].theta)
                starts = [("constrained", np.r_[o, a])]
                for name, pts in data.items():
                    pt = pts[k]
                    low, _, prev, _ = geom.allowed(m, pt.theta)
                    use = intersect(prev, box.rays(m, pt.theta)) or prev
                    amp = (
                        np.mean(band(use))
                        if use
                        else pt.amp
                        if pt.amp is not None
                        else low
                    )
                    starts.append((name, np.r_[pt.theta, amp]))
                for method, sample, model, t, amp in seeds:
                    if (sample, model) == (s, k):
                        starts.append((method, np.r_[t, amp]))
                out = fit(p, box, m, starts)
                base = [panel, s, k, origin.chi, old.chi]
                if out is None:
                    rows.append([*base, "open", *([""] * 23)])
                    print(*base[:3], "no witness found", flush=True)
                    continue
                f, a, slack, label = out
                active = "|".join(
                    box.labels[i] for i in np.flatnonzero(slack < 2 * GUARD)
                )
                rows.append(
                    [
                        *base,
                        "witness",
                        f.chi,
                        f.score,
                        f.chi - origin.chi,
                        f.chi - old.chi,
                        f.offset,
                        ratio(m, f.theta),
                        label,
                        active,
                        min(slack),
                        format(a, ".17g"),
                        *[format(c, ".17g") for c in f.theta],
                        *([""] * (13 - len(f.theta))),
                    ]
                )
                anchors.extend(
                    [panel, s, k, *row, "within"] for row in box.anchors(m, f.theta, a)
                )
                print(*base[:3], f.chi - old.chi, active, flush=True)
    write(
        args.out / (prefix + "_joint.csv"),
        "panel sample training model outcome earlier peaks common low high",
        reports,
    )
    write(
        args.out / (prefix + "_refit.csv"),
        "panel sample model initial old result chi2 Q loss increment shift R start tight margin amplitude h "
        + " ".join("p" + str(i) for i in range(1, 13)),
        rows,
    )
    write(
        args.out / (prefix + "_rechecked.csv"),
        "panel sample model tracer A parallel transverse cut loss outcome",
        anchors,
    )


if __name__ == "__main__":
    run(Bench(options()))
