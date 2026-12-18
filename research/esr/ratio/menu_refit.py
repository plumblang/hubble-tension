"""Refit every joint radial survivor under the same 57 overlapping requirements."""

import numpy as np
from scipy.linalg import block_diag

from accommodate import GUARD, fit
from checks import points
from cluster_fit import convention, table
from cluster_proof import refits
from cluster_refit import Peaks
from cluster_strict import NAMES, profiles
from decisions import lookup
from family import PANELS, blocks
from joint import MAIN, Bench, MixedPool, ratio
from joint_audit import Contrast
from releases import MODELS, options, write
from reserve import NONE
from ruler_profile import Geometry
from sn_calibration import MAG, catalogs
from survivor_ratio import FORMS

# isort: split
from fitting import cardinal

BUDGET = 4.2


class AllLimits(Peaks):
    def __init__(self, b):
        out = b.args.out
        g = Geometry(b)
        super().__init__(
            g,
            "strict",
            {p.tag: p for p in profiles(out)},
            convention(b.args)[2][2],
            NAMES,
        )
        # Obtain exactly the same individual thresholds as the stand-alone test.
        self.radial = dict(blocks(b))
        if tuple(self.radial) != PANELS:
            raise ValueError("different reductions")
        limits = {
            r["data"]: float(r["limit"])
            for r in table(out / "family.csv")
            if r["model"] == "lcdm"
        }
        self.rad_limit = np.array([limits[k] for k in PANELS])
        self.r_y = np.concatenate([d.y for d in self.radial.values()])
        self.r_w = block_diag(*[d.W for d in self.radial.values()])
        self.r_start = np.cumsum([0, *[len(d.z) for d in self.radial.values()]])[:-1]
        redshifts = np.concatenate([d.z for d in self.radial.values()])
        self.r_idx = np.searchsorted(g.z, redshifts)
        if not np.array_equal(g.z[self.r_idx], redshifts):
            raise ValueError("radial support")
        self.des = [Contrast(d) for d in catalogs(b.args)]
        self.nodes = 80
        scale, weights = [], []
        for d in self.des:
            z, P = cardinal(d.z, self.nodes)
            scale.append((d.mean - MAG * (d.w @ np.log(d.z / d.coast))) / d.sigma)
            weights.append((MAG / d.sigma) * (d.w @ P))
        self.center = np.array(scale)
        self.proj = np.array(weights)
        self.pool = MixedPool(np.r_[self.pool.z, z])
        self.labels.extend("radial_" + k for k in self.radial)
        self.labels.extend(["yfive", "dovekie"])

    def scores(self, x, eval_shape):
        n, a = self.nodes, x[-1]
        vals = eval_shape(x[:-1])
        old, J = super().scores(x, lambda _: tuple(v[:-n] for v in vals))
        r, d, dr, dd = vals
        r, dr = r[self.r_idx], dr[self.r_idx]
        u = self.r_w @ (a * r - self.r_y)
        du = self.r_w @ np.column_stack([a * dr, r])
        rad = 1.0 - np.add.reduceat(u * u, self.r_start) / self.rad_limit
        jac = (
            -2.0
            * np.add.reduceat(u[:, None] * du, self.r_start, axis=0)
            / self.rad_limit[:, None]
        )
        v = self.center - self.proj @ np.log(d[-n:] / self.pool.z[-n:])
        dv = -self.proj @ (dd[-n:] / d[-n:, None])
        sn = 1.0 - (v / BUDGET) ** 2
        ds = np.c_[-(2.0 / BUDGET**2) * v[:, None] * dv, np.zeros(2)]
        return np.r_[old, rad, sn], np.vstack([J, jac, ds])

    def direct(self, m, t, a):
        y = []
        for d in self.radial.values():
            v = d.W @ (a * m.evaluate(d.z, t)[0] - d.y)
            y.append(v @ v)
        return np.array(y), np.array([d.check(m, t)[1] for d in self.des])

    def confirm(self, m, x, slack):
        super().confirm(m, x, slack[:-6])
        radial, photo = self.direct(m, x[:-1], x[-1])
        diff = 1.0 - np.r_[radial / self.rad_limit, (photo / BUDGET) ** 2]
        if min(diff) <= 0.0 or np.max(abs(diff - slack[-6:])) > 1e-7:
            raise ValueError(("direct checks", m.label, diff, slack[-6:]))


def seeds(out, s):
    earlier = {
        k: np.r_[t, a] for _, name, k, t, a in refits(out, "strict") if name == s
    }
    pts = {k: points(out, s, k) for k in ("expanded", "chain_expanded")}
    common = {r["model"]: r for r in table(out / "common_fits.csv")}
    for k, r in common.items():
        if r["result"] != "common":
            continue
        radial = np.array(
            [
                r[c]
                for c in ["h", *[f"p{i}" for i in range(1, 13)], "amplitude"]
                if r[c]
            ],
            float,
        )
        start = [(j, np.r_[p[k].theta, p[k].amp]) for j, p in pts.items()]
        start.append(("radial", radial))
        if k in earlier:
            start.append(("strict", earlier[k]))
        yield k, start


def run(b, keep=None):
    out = b.args.out
    box = AllLimits(b)
    counts = lookup(out, "common", "model")
    rows, exam = [], []
    for s in MAIN:
        panel = b.panel(s, NONE)
        origin = points(out, s, NONE)
        start = dict(seeds(out, s))
        for k, m in MODELS.items():
            if keep and k not in keep:
                continue
            radial = counts[k,]
            base = [s, k, radial["result"], radial["outside"], origin[k].chi]
            if radial["result"] != "common":
                rows.append([*base, "fails_radial", *([""] * 22)])
                continue
            if k in FORMS.values():
                rows.append([*base, "fails_des", *([""] * 22)])
                continue
            result = fit(panel, box, m, start[k])
            if result is None:
                rows.append([*base, "open", *([""] * 22)])
                print(s, k, "open", flush=True)
                continue
            f, a, slack, label = result
            hits = "|".join(box.labels[i] for i in np.flatnonzero(slack < 2 * GUARD))
            rows.append(
                [
                    *base,
                    "witness",
                    f.chi,
                    f.score,
                    f.chi - origin[k].chi,
                    f.offset,
                    ratio(m, f.theta),
                    label,
                    hits,
                    min(slack),
                    format(a, ".17g"),
                    *[format(v, ".17g") for v in f.theta],
                    *([""] * (13 - len(f.theta))),
                ]
            )
            rad, des = box.direct(m, f.theta, a)
            exam.append([s, k, *rad, *des, *slack])
            print(
                s,
                k,
                round(f.chi - origin[k].chi, 6),
                round(f.score, 6),
                hits,
                flush=True,
            )
    if keep:
        return rows
    write(
        out / "menu_refit.csv",
        "sample model radial outside initial result chi2 Q loss shift R start tight margin amplitude h "
        + " ".join(f"p{j}" for j in range(1, 13)),
        rows,
    )
    write(
        out / "menu_limits.csv",
        "sample model official narrow expanded chain yfive dovekie "
        + " ".join("slack_" + key for key in box.labels),
        exam,
    )


if __name__ == "__main__":
    run(Bench(options()))
