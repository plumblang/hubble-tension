"""Retain one force strength and both period-dependent crossing tracks through the old fit."""

from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

import numpy as np

import crossing_controls
from crowding_dual import GRID, RADIUS, calibration
from crowding_models import COUNT, SLOPE, slopes
from crowding_rows import System, build, packed, require
from m31 import pp_weights
from panel_check import PANEL, old
from panel_rows import COUNTS, HOSTS, STEP, Panel, build as panel_data
from survey_response import table

SRC = Path(__file__).resolve().parent / "crossing"
TARGET = F("0.048")
PLATEAU = 44339195405
ALL_PLATEAU = 44163868081
PIVOTS = {1732: "266712", 1851: "298924", 1852: "299011"}
MODES = ("individual", "population", "all_hosts")
ROUNDING = F(1, 10**11)


def assign(second, third, active, panel, t):
    # All panel Cepheids on the third crossing. Spend the remaining calibration
    # on whole stars outside the panel. The extremal pair fixes the target gain.
    target = TARGET * (int(third[1851]) + int(third[1852])) * GRID / (2 * F(STEP))
    residual = target - int(t @ (third * active))
    score = t * (second - third)
    result = np.zeros(len(active), dtype=bool)
    for j in sorted(np.flatnonzero(active & ~panel), key=lambda i: -score[i]):
        if 0 < score[j] <= residual:
            result[j] = True
            residual -= int(score[j])
    require(
        not np.any(result & panel) and result.sum() == 33,
        "discrete crossing assignment",
    )
    return result


def clip(second, third, plateau):
    return np.clip(plateau, np.minimum(second, third), np.maximum(second, third))


@dataclass(frozen=True)
class Design:
    system: System
    sample: Panel
    t: np.ndarray
    weights: tuple
    active: np.ndarray
    panel: np.ndarray
    second: np.ndarray
    third: np.ndarray
    assigned: np.ndarray
    examples: dict

    def response(self, ratios):
        return F(int(self.t[:COUNT] @ ratios), GRID * SLOPE)

    def columns(self):
        x = self.system
        for j, i in enumerate(x.keep):
            label = f"r22_{i:04d}"
            if j >= COUNT:
                yield label, i, 0, 0, 0, 0, 0, 0, 0, self.t[j], 0, 0, 0
                continue
            period = format(Decimal.from_float(x.x[j, 41]), "f")
            yield (
                label,
                i,
                period,
                x.field[x.groups[j]],
                int(self.active[j]),
                int(self.panel[j]),
                self.second[j],
                self.third[j],
                int(self.assigned[j]),
                self.t[j],
                *(self.examples[k][j] for k in MODES),
            )

    def csv(self):
        return packed(
            "id row p potential active selected second third choice t individual population all_hosts",
            self.columns(),
        ).encode()


def inspect_archive(system):
    links = table("membership")
    records = {int(r["equation0"]): r for r in links if r["equation0"]}
    panel = np.isin(system.names, HOSTS)
    require(
        set(records) == set(np.flatnonzero(panel)) and len(records) == 515,
        "panel labels",
    )
    require(
        tuple(np.sum(np.array(system.names) == h) for h in HOSTS) == COUNTS,
        "panel counts",
    )
    for j, r in records.items():
        require(r["host"] == system.names[j], "wrong archive host")
    for i, star in PIVOTS.items():
        row = records[i]
        require(
            row["host"] == "N5643"
            and row["id"] == star
            and int(row["F160W_inset"]) >= 16
            and Decimal(row["min_photflam"]) == Decimal("1.9469945E-20")
            and Decimal(row["max_photflam"]) == Decimal("1.9494978E-20"),
            "triple identity and coverage",
        )
    return panel


def design(r22, pp):
    x = build(r22)
    t = calibration(x, pp)[0].grid()
    require(GRID == 10**19 and SLOPE == 10**10 and COUNT == 2150, "source units")
    active = x.active[x.groups[:COUNT]]
    panel = inspect_archive(x)
    require((active & panel).sum() == 476, "frozen field membership")
    w = pp_weights(pp, x.hosts[:37])["positional"]
    weights = tuple(w[h] for h in x.hosts[:37])
    step = TARGET / sum(v for v, m in zip(weights, x.active[:37], strict=True) if m)
    require(abs(step - F(STEP)) < F("5e-13"), "field step normalization")
    second, third = slopes(r22)
    assigned = assign(second, third, active, panel, t[:COUNT])
    examples = {
        "individual": np.where(assigned, second, third) * active,
        "population": clip(second, third, PLATEAU) * active,
        "all_hosts": clip(second, third, ALL_PLATEAU) * active,
    }
    return Design(
        x,
        panel_data(r22, pp),
        t,
        weights,
        active,
        panel,
        second,
        third,
        assigned,
        examples,
    )


def sources(data):
    for name, path in (
        ("law", old.WORKSPACE / "law.plumb"),
        ("panel", PANEL / "panel.plumb.in"),
        ("constraints", SRC / "constraints.plumb.in"),
        ("comparison", SRC / "comparison.plumb.in"),
        ("controls", SRC / "controls.plumb.in"),
    ):
        yield name + ".plumb", path.read_bytes()
    yield "data/controls.csv", crossing_controls.sources(data.sample)
    for name, content in data.sample.raw():
        if name in ("stars.csv", "tracers.json"):
            yield "data/" + name, content
    for name, content in data.system.raw():
        if name in ("equations.json", "original.fits", "ordinary.json", "metric.fits"):
            yield "data/" + name, content
    yield "data/crossings.csv", data.csv()


def calibration_error(data):
    # 1e-10 covers interpolation rounding, including clamping by either endpoint.
    size = F(sum(abs(v) for v in data.t[:COUNT]), GRID)
    error = size / SLOPE + 6 * RADIUS
    require(error < F("1.2e-10"), "historical weights too uncertain")
    for ratios in (*data.examples.values(), data.third * data.active):
        value = data.response(ratios)
        gain = TARGET / (value - error)
        uncertainty = gain / SLOPE + 6 * gain * error / value + F("5e-13")
        require(
            3 < value - error and gain < F(".016") and uncertainty < ROUNDING,
            "unresolved calibration",
        )
    return error
