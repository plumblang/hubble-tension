"""Apply two internal DES contrasts to frozen fits and all new conditional witnesses."""

from collections import Counter

import numpy as np

from checks import points
from cluster_fit import table
from cluster_proof import refits
from decisions import lookup
from joint import MAIN, ratio
from matching_proof import read
from releases import MODELS, options, write
from reserve import NONE
from sn_calibration import MAG, catalogs
from survivor_ratio import FORMS


def sample(out):
    older = lookup(out, "shared", "sample", "model", "training")
    peaks = lookup(out, "strict_joint", "sample", "model", "training")
    for s in MAIN:
        for k, pt in points(out, s, NONE).items():
            d = older[s, k, NONE]
            if d["status"] == "witness":
                p = peaks[s, k, "no_rulers"]
                status = p["outcome"]
                reason = "peaks" if status != "witness" else ""
            else:
                status, reason = d["status"], d["fail"] or "earlier_intersection"
            yield NONE, s, k, pt.theta, status, reason
    for case, s, k, t, _ in refits(out, "strict"):
        yield case, s, k, t, "witness", ""
    for (case, s, k, t, _), _ in read(out):
        yield case, s, k, t, "witness", ""


class Contrast:
    def __init__(self, d):
        w = d.weight()
        self.mean, self.sigma, *_ = d.contrast(w)
        self.z, self.w = d.z[w != 0], w[w != 0]
        self.coast = np.log1p(self.z)

    def check(self, m, t):
        dist = m.evaluate(self.z, t)[1]
        pred = MAG * self.w @ np.log(dist / self.coast)
        delta = (self.mean - pred) / self.sigma
        if not np.isfinite(delta):
            raise ValueError("nonfinite prediction")
        return pred, delta


def run(args):
    y, d = [Contrast(c) for c in catalogs(args)]
    data = []
    for case, s, k, t, geometry, reason in sample(args.out):
        m = MODELS[k]
        old, zold = y.check(m, t)
        new, znew = d.check(m, t)
        # A descriptive residual budget, never a fitted null distribution.
        failed = [
            name for name, v in (("yfive", zold), ("dovekie", znew)) if abs(v) > 4.2
        ]
        if failed and not reason:
            reason = failed[0]
        state = "within" if not failed and geometry == "witness" else "miss"
        scope = "family_des" if k in FORMS.values() else "point"
        data.append(
            [
                case,
                s,
                k,
                ratio(m, t),
                geometry,
                old,
                zold,
                new,
                znew,
                "|".join(failed),
                state,
                reason,
                scope,
            ]
        )
    write(
        args.out / "joint_audit.csv",
        "fit sample model R geometry yfive_pred yfive_residual dovekie_pred dovekie_residual missed_DES status first scope",
        data,
    )
    counts = Counter((r[0], r[1]) for r in data)
    totals = []
    for (case, s), n in counts.items():
        subset = [r for r in data if r[:2] == [case, s]]
        for label, j in [("geometry", 4), ("DES", 9), ("both", 10)]:
            ok = {4: "witness", 9: "", 10: "within"}[j]
            passed = {r[2] for r in subset if r[j] == ok}
            other = {r[2] for r in data if r[0] == case and r[1] != s and r[j] == ok}
            totals.append([case, s, label, n, len(passed), len(passed & other)])
    write(
        args.out / "joint_totals.csv",
        "fit sample checks tested within within_both_calibrations",
        totals,
    )
    # Keep unsupported hypothetical exact ratios out of the point-count denominator.
    expected = sum(
        r["result"] == "witness"
        for name in ("strict_refit.csv", "common_rate.csv")
        for r in table(args.out / name)
    )
    if len(data) != 2 * len(MODELS) + expected:
        raise ValueError("incomplete witness list")


if __name__ == "__main__":
    run(options())
