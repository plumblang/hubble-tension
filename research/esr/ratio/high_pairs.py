"""Overlapping reductions of high-redshift ratios, with no assigned ruler length."""

from dataclasses import dataclass
from itertools import chain

import numpy as np
from scipy.optimize import brentq

from cluster_fit import table
from direct import P95, Pair
from heritage import Profiles, surveys
from high_inputs import legacy
from published_shapes import NAMES, value
from releases import (
    DH,
    HIGH,
    Library,
    basis,
    forest,
    options,
    paper,
    pick,
    require,
    unified,
    write,
)

HIGH_TARGET = (1.5, 2.4)
SPLIT_Z = (2.13, 2.40, 2.81)


@dataclass(frozen=True)
class Entry:
    tag: str
    z: float
    y: float
    sigma: float

    @classmethod
    def get(cls, tag, z, g):
        c = pick(g, (z, DH))
        return cls(tag, z, c.y[0], np.sqrt(c.cov[0, 0]))


def early(args):
    d, _, _, _, eb = basis(args)
    u = unified(args)["narrow"]
    yield Entry.get("EQ2", 1.49, u)
    yield Entry.get("DR2", HIGH, d)
    for tag in ["bao", "plus"]:
        y, c = eb[tag].radial()
        yield Entry("DR16_" + tag, 1.48, y[0], np.sqrt(c[0, 0]))
    yield Entry.get("QSO1", 1.828, u)


def split(args):
    g = forest(args)["split"]
    require(
        paper(args, "2607.19619v3", [20]),
        [
            "2.81",
            "40.61",
            "0.94",
            "-1.1",
            "7.22",
            "0.17",
            "-0.490",
            "5.63",
            "0.22",
            "-0.24",
        ],
    )
    return [
        Entry.get("split213", 2.13, g),
        Entry.get("split240", 2.40, g),
        Entry("split281", 2.81, 7.22, 0.17),
    ]


def late(args):
    yield Entry.get("DR2", 2.33, Library(args.std).block("desi_dr2_bao"))
    yield from split(args)
    yield Entry.get("DR2_full", 2.33, forest(args)["full"])
    yield Entry.get("DR1", 2.33, surveys(args)[0])
    for item in legacy(args):
        yield Entry(*item)


class GridPair:
    """Conditional on the DR16 bilinear deviance grid and a Gaussian lower bin."""

    def __init__(self, g, first):
        self.x = 8.60106090298697 * g.grid[0][:, None]
        self.q = g.values - np.min(g.values)
        self.y, self.sd = first.y, first.sigma
        self.minimum = self.x[np.argmin(self.q) // self.q.shape[1], 0] / self.y
        if min(self.q[[0, -1]].min(), self.q[:, [0, -1]].min()) < P95:
            raise ValueError("95% support touches a grid edge")

    def cost(self, r):
        # At fixed radial coordinate the minimum over transverse interpolation
        # is at a knot. Each radial segment then has a quadratic objective.
        a, b = self.x[:-1], self.x[1:]
        slope = np.diff(self.q, axis=0) / (b - a)
        x = np.clip(self.y * r - slope * (self.sd * r) ** 2 / 2, a, b)
        return np.min(self.q[:-1] + slope * (x - a) + ((x / r - self.y) / self.sd) ** 2)

    def bounds(self, budget):
        # The projected union is connected when the radial profile sublevel
        # is connected. Each occupied radial value includes its zero-cost
        # Gaussian centre. Adjacent occupied knots must share a column below cut.
        occupied = np.flatnonzero(self.q.min(axis=1) <= budget)
        rows = self.q[occupied] <= budget
        if np.any(np.diff(occupied) != 1) or not np.all(
            (rows[:-1] & rows[1:]).any(axis=1)
        ):
            raise ValueError("check disconnected projected region")
        return [
            brentq(lambda r: self.cost(r) - budget, a, b, xtol=1e-14)
            for a, b in [(0.1, self.minimum), (self.minimum, 1.5)]
        ]


def bands(out, panel="BAO"):
    shapes = {
        r["model"]: (float(r["lower"]), float(r["upper"]))
        for r in table(out / "published_outer.csv")
        if r["panel"] == panel
    }
    if set(shapes) != set(NAMES):
        raise ValueError(panel)
    return shapes


def prediction(shapes, z):
    return {k: [value(k, p, z) for p in shapes[k][::-1]] for k in NAMES}


def run(args):
    scale = bands(args.out)
    low, high = list(early(args)), list(late(args))
    g = Profiles(args).lya
    rows = []
    for a in [*low, *split(args)[:2]]:
        for b in high:
            if a.z >= b.z or (a.z > 2 and not b.tag.startswith("split")):
                continue
            p = Pair(
                a.tag + "_" + b.tag,
                (a.z, b.z),
                np.array([b.y, a.y]),
                np.diag(np.square([b.sigma, a.sigma])),
                "zero",
            )
            pred = prediction(scale, p.z)
            r = [*chain.from_iterable(pred.values())]
            if min(np.diff(y)[0] for y in pred.values()) < 0:
                raise ValueError("swapped predictions")
            rows.append(
                [
                    a.tag,
                    b.tag,
                    *p.z,
                    a.y,
                    a.sigma,
                    b.y,
                    b.sigma,
                    "Gaussian",
                    p.value,
                    *p.bounds(1),
                    *p.bounds(P95),
                    *p.bounds(P95, rho=-1),
                    *r,
                    *[p.cost(np.clip(p.value, *v)) for v in pred.values()],
                ]
            )
    for a in low:
        proj = GridPair(g, a)
        p = prediction(scale, (a.z, 2.334))
        rows.append(
            [
                a.tag,
                "DR16_grid",
                a.z,
                2.334,
                a.y,
                a.sigma,
                proj.minimum * a.y,
                "",
                "grid",
                proj.minimum,
                *proj.bounds(1),
                *proj.bounds(P95),
                "",
                "",
                *chain.from_iterable(p.values()),
                *[proj.cost(np.clip(proj.minimum, *v)) for v in p.values()],
            ]
        )
    write(
        args.out / "high_pairs.csv",
        "low high z_low z_high U_low sd_low U_high sd_high method R lo1 hi1 lo95 hi95 any_lo95 any_hi95 "
        "lcdm_lo lcdm_hi exp_lo exp_hi index_lo index_hi lcdm_near_cost exp_near_cost index_near_cost",
        rows,
    )


if __name__ == "__main__":
    run(options())
