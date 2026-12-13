"""Reconstruct the original rows and the fixed field corners from pinned inputs."""

import csv
from dataclasses import dataclass
from fractions import Fraction as F
import json
from pathlib import Path
import sys

import numpy as np

from metric import Metric, brightening

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parent / "pantheon_screening"
sys.path.insert(0, str(SCREEN))
from targets import ANCHORS, EXAMPLES, TARGET, interval, read_fields, responders  # noqa: E402
from calibrators import EDGE, inputs, order, source  # noqa: E402
from study import PINS, POINTS  # noqa: E402

STEPS = {"unshifted": "0", "uniform": "0.032", "sharp": POINTS["matched"]}
STEPS.update({name: row[-1] for name, row in EXAMPLES.items()})
FIELDS = ("sharp", *EXAMPLES)


def standard(root, name):
    return json.loads("\n".join(source(root / "std/data" / name, PINS[name])))


def pairs(root):
    axes = standard(root, "cchp_r24_paired.axes.json")["items"]
    rows = standard(root, "cchp_r24_paired.table.json")["rows"]
    labels = [r["label"] for r in rows]
    if len(set(labels)) != 10 or len(labels) != 10 or labels[-2:] != ["N5643", TARGET]:
        raise ValueError("unexpected paired host sample")
    for j, (axis, h) in enumerate(zip(axes, labels, strict=True), 1):
        if axis["id"] != h or axis["coordinate"] != f"h={j}":
            raise ValueError("mismatched paired axis")
    return {r["label"]: r["values"] for r in rows}


def corner(field, hosts, screened, width):
    high = set(ANCHORS) | set(screened)
    places = {h: interval(field[h], width)[int(h in high)] for h in hosts | high}
    cut = min(places[h] for h in high)
    active = {h for h in hosts if places[h] < cut}
    if active != responders(field, hosts, screened, width):
        raise ValueError("inconsistent field corner")
    return places, cut, active


@dataclass
class Catalogue:
    indices: list
    names: list
    rows: list
    cov: np.ndarray
    fields: dict
    pairs: dict
    places: dict
    active: dict

    @property
    def y(self):
        return [F(r["m_b_corr"]) - F(r["CEPH_DIST"]) for r in self.rows]

    def mask(self, name):
        return [int(h in self.active[name]) for h in self.names]


def load(directory, root):
    _, cov, labels, indices, _, _, _ = inputs(directory)
    release = order.load(directory)
    rows = [release.rows[i] for i in indices]
    names = list(map(str, labels))
    hosts = set(names)
    paired = pairs(root)
    if not paired.keys() <= hosts:
        raise ValueError("unmatched paired host")
    fields = read_fields(directory)
    places = {}
    active = {"unshifted": set(), "uniform": hosts}
    refs = {"sharp": (EDGE, "1", set())}
    for key, (proxy, width, all_off, _, _) in EXAMPLES.items():
        refs[key] = (proxy, width, set(paired) if all_off else {TARGET})
    for key, (proxy, width, off) in refs.items():
        values, cut, hit = corner(fields[proxy], hosts, off, F(width))
        if off and cut != values[TARGET]:
            raise ValueError("NGC 7250 no longer sets the cut")
        places[key] = values
        active[key] = hit
    if [len(active[k]) for k in FIELDS] != [32, 7, 8, 9]:
        raise ValueError("unexpected responder counts")
    return Catalogue(indices.tolist(), names, rows, cov, fields, paired, places, active)


def exact(cov):
    return np.array([[F(float(e)) for e in row] for row in cov], dtype=object)


def profiles(data):
    metric = Metric(exact(data.cov))
    return {name: metric.response(data.y, data.mask(name)) for name in STEPS}


def decimal(value, places):
    """Round a rational or an enclosure only if both ends give the same digits."""
    if isinstance(value, tuple):
        a, b = [decimal(x, places) for x in value]
        if a != b:
            raise ValueError("uncertain rounding")
        return a
    scale = 10**places
    n = round(value * scale)
    return f"{'-' if n < 0 else ''}{abs(n) // scale}.{abs(n) % scale:0{places}d}"


def profile_table(data, fits, stream):
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(
        [
            "case",
            "responding_hosts",
            "shifted_curves",
            "x",
            "step_mag",
            "weight",
            "shift_mag",
            "fitted_mb_mag",
            "profile_chi2",
            "fixed_chi2",
        ]
    )
    for name, fit in fits.items():
        step = brightening(STEPS[name])
        scores = fit.scores(step)
        out.writerow(
            [
                name,
                len(data.active[name]),
                sum(data.mask(name)),
                STEPS[name],
                decimal(step, 12),
                decimal(fit.weight, 12),
                decimal(tuple(fit.weight * a for a in step), 12),
                decimal(scores.mean, 12),
                decimal(scores.profile, 10),
                decimal(scores.fixed, 10),
            ]
        )
