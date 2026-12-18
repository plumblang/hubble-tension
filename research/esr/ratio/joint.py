"""Conditional fits and omissions. Reuse the expansion likelihood and its exact menu."""

import csv

import numpy as np

from geometry import Geometry, eboss, panels, replacements, score
from releases import (
    DH,
    LOW,
    MODELS,
    TARGET,
    basis,
    options,
    write,
)
from unionsn import diagrams

# isort: split
from fitting import Panel, Photometry
from forecasts import Forecast
from monotone import MixedPool, solve
from search import Study

MAIN = ("des", "des_step")
CASES = ("narrow", "expanded", "absent_pair", "absent_forest", "narrow_full")
PROBE = Forecast("H_ratio", *TARGET)
PAIR_Z = (LOW, 1.49)
FIELDS = (
    "model k chi2 sn cc geometry Q intercept step amp R pair_R active nfev optimality direct_gap h "
    + " ".join(f"p{i}" for i in range(1, 13))
)


def ratio(m, t, z=TARGET):
    low, high = m.evaluate(z, t)[0]
    return high / low


def remove(b, zs):
    mask = np.isin(b.z, zs)
    if np.any(b.cov[np.ix_(mask, ~mask)]):
        raise ValueError("requires conditional omission")
    return b.subset(~mask)


def make_panel(sn, cc, b):
    out = Panel(sn, cc, Geometry(b) if b else None)
    out.pool = MixedPool(out.pool.z)
    return out


class Bench:
    def __init__(self, args):
        self.args = args
        self.study = Study(args, write_overlap=False)
        self.d, _cc, _old, self.sf, self.eb = basis(args)
        self.sn = self.study.sn | dict(diagrams(args))
        self.sn["des_only"] = self.sn["des"].subset(self.sn["des"].survey == 10)
        self.photos = {}
        self.blocks = panels(args, self.d)
        self.galaxies, self.forests, self.angular = replacements(args, self.d)
        b = self.blocks["narrow"]
        self.blocks.update(
            absent_pair=remove(b, PAIR_Z),
            absent_forest=remove(b, [2.33]),
            absent_rulers=None,
            radial_only=b.subset(b.role == DH),
            dr16_bao=eboss(self.eb["bao"]),
            dr16_plus=eboss(self.eb["plus"]),
        )
        for tag, d in self.sf.items():
            # Omit the BGS AP coordinate dominated by the analysis prior.
            self.blocks[tag] = d.subset((d.z > 0.35) | (d.role == "bao.d_v_over_r_d"))
        self.blocks["narrow_minus_adjacent"] = remove(b, [LOW, 1.299, 1.49, 1.828])
        self.blocks["no_pair_or_forest"] = remove(b, [*PAIR_Z, 2.33])

    def photo(self, sample):
        if sample not in self.photos:
            step = sample.endswith("_step")
            base = sample.removesuffix("_step")
            self.photos[sample] = Photometry(self.sn[base], step)
        return self.photos[sample]

    def panel(self, sample, case, cc=None):
        return make_panel(
            self.photo(sample), self.study.cc if cc is None else cc, self.blocks[case]
        )


def check(p, r):
    m, t = r.model, r.theta
    low, high, _ = m.box()
    if (
        not r.ok
        or not np.all(np.isfinite(t))
        or np.min(t - low) < -1e-9
        or np.max(t - high) > 1e-9
    ):
        raise ValueError((m, t, "invalid solution"))
    clocks = p.cc
    cc = clocks.W @ (t[0] / m.evaluate(clocks.z, t)[0] - clocks.y)
    sn = p.sn.direct(m, t)[0]
    gap = max(abs(sn - r.sn), abs(cc @ cc - r.clocks))
    if p.bao is not None:
        b = p.bao.block
        a, cost = score(b, *m.evaluate(b.z, t))
        gap = max(gap, abs(a - r.amp[0]), abs(cost - r.bao))
    if gap > 1e-5:
        raise ValueError(("uncompressed discrepancy", m.label, gap))
    return gap


def line(p, r):
    k = len(r.theta)
    return [
        r.model.label,
        k,
        r.chi,
        r.sn,
        r.clocks,
        r.bao,
        r.score,
        r.intercept,
        r.offset,
        r.amp[0] if len(r.amp) else "",
        ratio(r.model, r.theta),
        ratio(r.model, r.theta, PAIR_Z),
        "|".join(map(str, r.active)),
        r.nfev,
        r.gradient,
        check(p, r),
        *[format(v, ".17g") for v in r.theta],
        *([""] * (13 - k)),
    ]


def load_results(out, sample, case, p):
    found = {}
    with (out / "fits" / f"{case}_{sample}.csv").open() as f:
        for row in csv.DictReader(f):
            k = row["model"]
            t = np.array(
                [row["h"]] + [row["p" + str(j)] for j in range(1, int(row["k"]))], float
            )
            r = p.result(MODELS[k], t)
            if k in found or not r.ok or abs(r.chi - float(row["chi2"])) > 1e-5:
                raise ValueError(("stale or duplicate", case, sample, k))
            found[k] = r
    if set(found) != set(MODELS):
        raise ValueError((case, sample, "incomplete menu"))
    return found


def starts(m):
    low, high, seed = m.box()
    for a, h in [(0.4, 60.0), (1.8, 80.0)]:
        t = np.clip(seed * a, low + 1e-6, high - 1e-6)
        t[0] = h
        yield t
    if m.label == "cpl":
        for om, w, wa in [
            (0.01, -0.75, 1.0),
            (0.1, -0.5, 2.0),
            (0.15, -1.5, -3.0),
            (0.5, -1.5, -2.0),
            (0.75, -1.0, 2.0),
        ]:
            yield np.array([70.0, om, w, wa])


def trials(p, m, data=None):
    # All starts are deterministic and independent of the omitted coordinates.
    found = [solve(p, m, data)]
    for seed in starts(m):
        r = p.fit(m, start=seed, data=data, limit=600)
        if not r.ok:
            r = p.fit(m, start=r.theta, data=data, limit=2000)
        if not r.ok:
            raise ValueError((m.label, "alternative start"))
        found.append(r)
    best = min(r.chi for r in found)
    return next(r for r in found if r.chi <= best + 1e-7), found


def all_curves(bench, sample, case):
    folder = bench.args.out / "fits"
    folder.mkdir(exist_ok=True)
    p = bench.panel(sample, case)
    rows, starts_log = [], []
    for k, m in MODELS.items():
        r, tested = trials(p, m)
        rows.append(line(p, r))
        starts_log.append(
            [
                k,
                len(tested),
                tested[0].chi - r.chi,
                max(v.chi - r.chi for v in tested),
                sum(v.chi - r.chi > 1e-5 for v in tested),
            ]
        )
    write(
        folder / f"starts_{case}_{sample}.csv",
        "model starts first_excess worst_excess above_1e_minus_5",
        starts_log,
    )
    write(folder / f"{case}_{sample}.csv", FIELDS, rows)
    ref = next(v for v in rows if v[0] == "lcdm")
    equivalent = next(v for v in rows if v[0] == "p2_1")
    if abs(ref[2] - equivalent[2]) > 1e-6:
        raise ValueError("nested reference")
    print(
        sample,
        case,
        "reference",
        ref[2],
        "best",
        min(rows, key=lambda v: v[2])[:3],
        "Q",
        min(rows, key=lambda v: v[6])[0],
        flush=True,
    )


def main():
    def extra(p):
        p.add_argument("--sample", choices=MAIN)

    args = options(extra)
    bench = Bench(args)
    for sample in [args.sample] if args.sample else MAIN:
        for case in CASES:
            all_curves(bench, sample, case)


if __name__ == "__main__":
    main()
