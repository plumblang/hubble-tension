"""Trace nearby predictions for every extension fit and each later repair."""

import numpy as np

from cluster_fit import table
from continuation import radial
from control_growth import controls
from joint import MAIN, Bench, check, ratio
from local_direction import MEASURES, compress
from local_disks import hosts
from local_light import PP, ZTF, pantheon, predictions, score, subjects, ztf
from local_refit import BENT
from local_sample import load
from menu_summary import flag
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from disk_refit import CUT, cost
from observations import SOURCES, load_cov
from physics import rates


def candidates(args):
    yield from subjects(args)
    yield from controls(args.out)
    for r in table(args.out / "local_repair.csv"):
        t = np.array(
            [float(r[k]) for k in ["h", *[f"p{j}" for j in range(1, 13)]] if r[k]]
        )
        yield "repair", r["sample"], r["model"], t, float(r["amplitude"])


def light(args, items):
    keys = [i[:3] for i in items]
    refs = np.array([keys.index(("continued", s, "lcdm")) for _, s, _ in keys])
    low = keys.index(("continued", MAIN[1], "lcdm"))
    high = keys.index(("continued", MAIN[1], BENT))
    data = load(args)
    cov, _ = load_cov(args.cache / SOURCES[1][1])
    curves = predictions(items)
    old = {
        (r["law"], r["sample"], r["model"], r["variant"]): r
        for r in table(args.out / "local_light.csv")
        if (r["catalogue"] == "ztf" or r["variant"] == "near")
    }
    detail, loss, pulls = [], {}, {}
    for source, cases in (("ztf", ZTF), ("pp", PP)):
        for tag in cases:
            d = ztf(data, tag) if source == "ztf" else pantheon(data, cov, tag)
            y = curves(d.z.tobytes())
            q, norm, *_ = score(d, y, refs)
            diff = q - q[refs]
            if source == "ztf" or tag == "near":
                loss[tag] = diff
                for i, key in enumerate(keys):
                    r = old.pop((*key, tag), None)
                    if r and abs(float(r["delta_chi"]) - diff[i]) > 1.0e-7:
                        raise ValueError(("same calibration", key, tag))
            if tag in MEASURES and (source == "ztf" or tag == "near"):
                w, obs, sd = compress(d, y[:, low], y[:, high])
                pulls[tag] = (obs - w @ (y - y[:, [low]])) / sd
            for i, (law, s, k) in enumerate(keys):
                if law == "repair" or (k in ("cpl", "fluid") and law != "continued"):
                    detail.append(
                        [source, tag, law, s, k, len(y), q[i], diff[i], norm[i]]
                    )
    if old:
        raise ValueError("missing old forecasts")
    write(
        args.out / "local_follow.csv",
        "catalogue variant law sample model n chi delta_chi separation",
        detail,
    )
    return loss, pulls


def run(b):
    args = b.args
    items = list(candidates(args))
    if len({r[:3] for r in items}) != len(items):
        raise ValueError("ambiguous trace")
    loss, pulls = light(args, items)
    values = np.array([v for _, v in hosts(args)])
    high = {(r["sample"], r["model"]): r for r in table(args.out / "high_fit.csv")}
    repairs = {
        (r["sample"], r["model"]): r for r in table(args.out / "local_repair.csv")
    }
    rows = []
    for i, (law, s, k, t, A) in enumerate(items):
        f = b.panel(s, NONE)
        m = MODELS[k]
        r = f.result(m, t)
        check(f, r)
        base = high[s, "lcdm"]
        delta = r.chi - float(base["chi"])
        shift = r.score - float(base["Q"])
        if abs(shift - delta - 2 * (len(t) - 2 + m.code())) > 1.0e-5:
            raise ValueError("different complexity")
        flow = cost(m, t, values)
        conflict = flow > CUT
        fix = repairs.get((s, k)) if law == "continued" else None
        if conflict != bool(fix):
            raise ValueError(("missing repair", law, s, k))
        z = np.linspace(0.0, 2.81, 2811)
        y = rates(m, t, z)
        rr = radial(m, t, z)
        if min(rr) <= 0 or np.max(abs(y[:, 0] * rr**2 * (1 + z) ** 3 - 1)) > 1.0e-8:
            raise ValueError("continued branch")
        cap = min(y[:, 1])
        rows.append(
            [
                law,
                s,
                k,
                "prior_AP_conflict" if law == "menu" else "within",
                t[0],
                A,
                ratio(m, t),
                m.elapsed(t, 0.7, 1.5),
                r.offset,
                delta,
                shift,
                min(y[:, 0]),
                cap,
                z[np.argmin(y[:, 1])],
                flag(cap, 0.25),
                flag(cap, 0.30),
                flow,
                "repaired" if fix else "inside",
                fix["cost"] if fix else "",
                *[loss[n][i] for n in MEASURES],
                *[pulls[n][i] for n in MEASURES],
            ]
        )
    write(
        args.out / "local_summary.csv",
        "law sample model extended h ruler R dt_Gyr offset delta_chi delta_Q "
        "density_cap canonical_cap z_min dust025 dust030 flow disks repair_cost "
        + " ".join(f"delta_{n}" for n in MEASURES)
        + " "
        + " ".join(f"common_pull_{n}" for n in MEASURES),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
