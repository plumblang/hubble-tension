"""Replay radial envelopes, then test their shapes on calibrated candles and clocks."""

from collections import defaultdict
from dataclasses import replace

import numpy as np

from cluster_fit import table
from continuation import radial
from joint import MAIN, Bench
from radial_bounded import Bounded
from radial_minimax import Experiment, Linear
from radial_named import LINKED
from radial_network import inputs, panels
from releases import MODELS, options, write
from reserve import NONE
from resolving import retained


def parameters(r):
    return np.array(
        [float(r[k]) for k in ["h", *[f"p{i}" for i in range(1, 13)]] if r[k]]
    )


def trials(a):
    out = {}
    for source in ("linear", "named", "bounded"):
        for r in table(a.out / f"radial_{source}.csv"):
            key = (r["suite"], r["model"])
            if key in out:
                raise ValueError(key)
            out[key] = r
    if {k for s, k in out if s == "all"} != set(MODELS):
        raise ValueError("incomplete menu")
    return out


def obstructions(a):
    out = defaultdict(list)
    for suite, file in [("all", "separation"), ("bounded", "bounded_separation")]:
        for r in table(a.out / f"radial_{file}.csv"):
            out[suite, r["model"]].append(r)
    return out


def certify(X, m, t, rows):
    if not rows:
        return ["", "", ""]
    if "parts" in rows[0]:
        parts = int(rows[0]["parts"])
        lower = Bounded(X, m, parts, False)
        upper = Bounded(X, m, parts, True)
    else:
        lower = upper = Linear(X, m)
    w = float(rows[0]["lower"])
    ids = [int(r["j"]) for r in rows]
    weights = np.array([float(r["weight"]) for r in rows])
    if (
        len(set(ids)) != len(ids)
        or min(weights) <= 0
        or [lower.names[i] for i in ids] != [r["term"] for r in rows]
    ):
        raise ValueError("incorrect signed combination")
    projected = np.sum(
        lower.matrix(w)[ids].astype(np.longdouble) * weights[:, None], axis=0
    )
    cap = lower.support(projected)
    if cap >= -1.0e-10 or abs(cap - float(rows[0]["cap"])) > 1.0e-9:
        raise ValueError((m.label, "incorrect separation"))
    q = t[1:] if m.label != "cubic" else t**-2
    d = q.astype(np.longdouble)
    margin = np.min(upper.control[:, 0] + upper.control[:, 1:] @ d, initial=1.0)
    if margin < -1.0e-10:
        raise ValueError((m.label, margin))
    return [len(ids), float(cap), float(margin)]


def project(X, m, t):
    # Simultaneous 47-step scalar bisections, with no use of ordered pairs.
    f = radial(m, t, X.z)[X.idx]
    v = np.where(X.inv, f, 1 / f)
    idx = X.sets[:-1]
    lo, hi = np.zeros(len(idx)), np.maximum.reduceat(X.y / X.s, idx)
    track = np.repeat(np.arange(len(idx)), np.diff(X.sets))
    for _ in range(47):
        mid = (lo + hi) / 2
        err = mid[track] * X.s
        valid = np.maximum.reduceat((X.y - err) / v, idx) <= np.minimum.reduceat(
            (X.y + err) / v, idx
        )
        lo, hi = np.where(valid, lo, mid), np.where(valid, mid, hi)
    scale = np.minimum.reduceat((X.y + hi[track] * X.s) / v, idx)
    res = (v * scale[track] - X.y) / X.s
    if min(scale) <= 0 or max(abs(np.maximum.reduceat(abs(res), idx) - hi)) > 1.0e-8:
        raise ValueError("incorrect profile")
    for i, g in enumerate(X.panels):
        q = res[X.sets[i] : X.sets[i + 1]]
        yield [
            g[0].panel,
            hi[i],
            format(scale[i], ".17g"),
            g[np.argmin(q)].i,
            g[np.argmax(q)].i,
        ]


def run(b):
    a = b.args
    X = Experiment(dict(panels(inputs(a.out)[0]))["all"])
    data = trials(a)
    terms = obstructions(a)
    refs = retained(a)
    p = {s: b.panel(s, NONE) for s in MAIN}
    cc = b.study.cc
    ref = {s: p[s].result(MODELS["lcdm"], refs[s, "lcdm"][1]) for s in MAIN}
    for s, g in ref.items():
        ref[s] = replace(g, sn=p[s].sn.direct(g.model, g.theta)[0])
    amps, rows = [], []
    for j, ((suite, k), r) in enumerate(data.items()):
        m = MODELS[k]
        t = parameters(r)
        low, high, _ = m.box()
        if min(t - low) < -1.0e-9 or min(high - t) < -1.0e-9:
            raise ValueError("outside prior")
        quality = certify(X, m, t, terms[suite, k])
        v = list(project(X, m, t))
        width = max(row[1] for row in v)
        if (
            max(abs(width - float(r["upper"])), abs(width - X.compute(m, t)[0]))
            > 1.0e-7
        ):
            raise ValueError("radial bisection")
        amps.extend([suite, k, *q] for q in v)
        if k not in (*LINKED, "cubic"):
            y = cc.W @ cc.y
            e = cc.W @ (1 / radial(m, t, cc.z))
            t[0] = np.clip((y @ e) / (e @ e), low[0], high[0])
        for s in MAIN:
            g = p[s].result(m, t)
            # Very steep unrestricted fits can invalidate the 80-node
            # interpolation. Use the original SN rows in every reported cost.
            sn, beta = p[s].sn.direct(m, t)
            direct = abs(sn - g.sn)
            g = replace(g, sn=sn, offset=beta[1] if len(beta) > 1 else 0.0)
            v = ref[s]
            rows.append(
                [
                    suite,
                    k,
                    s,
                    width,
                    r["R"],
                    t[0],
                    g.offset,
                    g.sn - v.sn,
                    g.clocks - v.clocks,
                    g.chi - v.chi,
                    g.score - v.score,
                    direct,
                    *quality,
                ]
            )
        if j % 200 == 0:
            print(j, k, flush=True)
    write(
        a.out / "radial_scales.csv",
        "suite model panel width scale negative positive",
        amps,
    )
    write(
        a.out / "radial_candles.csv",
        "suite model sample width R h step dSN dCC training dQ direct_gap terms cap margin",
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
