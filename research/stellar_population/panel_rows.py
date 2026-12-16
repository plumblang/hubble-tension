"""Rebuild the eleven-host development panel from the pinned R22 release."""

from dataclasses import dataclass
from decimal import Decimal as D
from fractions import Fraction as F

import numpy as np

import central_check as central
import injection as inj
from balance import HOSTS, inputs
from colour import packed
from geometric import ROUNDED
from information import _axis_bytes, _fits_bytes
from population import CONTROL, PANEL, positional

require = central.require
COUNTS = (28, 18, 22, 54, 251, 21, 33, 16, 33, 9, 30)
SCALE = sum(ROUNDED)
NUMERATORS = ROUNDED + (-SCALE // 2,) * 2
WEIGHTS = tuple(F(n, SCALE) for n in NUMERATORS)
ENHANCEMENT = "0.012061102659916747"
STEP = "0.06255470485716"
B = "-0.0094394754"
GAMMA = "-0.2235716499"


@dataclass(frozen=True)
class Panel:
    labels: tuple[str, ...]
    indices: np.ndarray
    group: np.ndarray
    potential: tuple[D, ...]
    period: np.ndarray
    hband: np.ndarray
    metal: np.ndarray
    magnitude: np.ndarray
    metric: np.ndarray
    signal: np.ndarray

    @property
    def assignment(self):
        return self.group[:, None] == np.arange(len(HOSTS))

    @property
    def residual(self):
        # A within-host difference of means cancels both fitted intercepts.
        return self.magnitude - float(B) * self.period - float(GAMMA) * self.metal

    def raw(self):
        def exact(v):
            return format(D.from_float(float(v)), "f")

        fields = "id row group potential period H rhs metal share members"
        data = packed(
            fields,
            (
                (
                    self.labels[j],
                    int(i),
                    g + 1,
                    self.potential[j],
                    exact(self.period[j]),
                    f"{self.hband[j]:.2f}",
                    exact(self.magnitude[j]),
                    exact(self.metal[j]),
                    NUMERATORS[g],
                    COUNTS[g],
                )
                for j, (i, g) in enumerate(zip(self.indices, self.group, strict=True))
            ),
        )
        yield "stars.csv", data.encode()
        yield "tracers.json", _axis_bytes("tracers", self.labels, "panel.star")
        yield (
            "coefficients.json",
            _axis_bytes("coefficients", HOSTS, "panel.coefficient"),
        )
        yield "assignment.fits", _fits_bytes(self.assignment.T)
        yield "metric.fits", _fits_bytes(self.metric)


def build(r22, pp):
    names, _, slopes, _ = inj.population(r22)
    design = inputs(r22)
    indices = np.flatnonzero(np.isin(names, HOSTS))
    np.testing.assert_array_equal(indices, design.indices)
    np.testing.assert_array_equal(names[indices], np.array(HOSTS)[design.host])
    require(tuple(np.bincount(design.host)) == COUNTS, "host counts")
    require(
        HOSTS == PANEL + CONTROL and SCALE == 901507155160,
        "panel order or normalization",
    )
    require(sum(WEIGHTS[:9]) == 1 and sum(WEIGHTS) == 0, "common mode")
    y, x, cov, keep = inj.r22_inputs(r22)
    require(
        np.flatnonzero(x[indices, 37:].any(axis=0)).tolist() == [1, 4, 6],
        "unexpected within-host design",
    )
    np.testing.assert_array_equal(cov[np.ix_(indices, indices)], design.metric)
    fields, _, active = inj.central_potential(r22, set(names))
    table = central.rows(central.WORKSPACE / "data/transfer.csv")
    shares = {r["id"]: F(r["panel"]) for r in table}
    require(
        len(table) == len(shares) == 37 and set(shares) == set(names), "old panel map"
    )
    require(
        {h: v * 10**12 for h, v in shares.items() if v}
        == dict(zip(HOSTS, NUMERATORS, strict=True)),
        "old panel weights",
    )

    # The old assignment must actually give the calibration correction. Recompute
    # the 3,138-equation fit, with the 77 SN equations and column 42 removed.
    fit = inj.WhitenedFit(np.delete(x[keep], 42, axis=1), cov[np.ix_(keep, keep)])
    beta = fit.coefficients(y[keep])
    np.testing.assert_allclose(
        beta[[41, 42]], [float(B), float(GAMMA)], atol=5e-11, rtol=0
    )
    np.testing.assert_array_equal(
        np.isin(names[indices], sorted(active)), design.host < 9
    )
    raw = np.zeros(len(keep))
    raw[:2150] = np.isin(names, sorted(active)) * slopes
    require(np.count_nonzero(raw) == 1555, "field membership")
    old = fit.coefficients(raw)[:37]
    np.testing.assert_allclose(
        old, [float(r["response"]) for r in table], atol=7e-12, rtol=0
    )
    cal = positional(pp)
    require([r["id"] for r in table] == sorted(cal), "calibrator order")
    weights = np.array([cal[h] for h in sorted(cal)])
    gain = 2.5 * np.log10(1 + float(ENHANCEMENT))
    require(abs(gain * (weights @ old) - 0.048) < 1e-12, "stellar assignment changed")
    require(
        abs(float(STEP) * sum(cal[h] for h in sorted(active)) - 0.048) < 1e-12,
        "step assignment changed",
    )

    records = [
        tuple(v.strip() for v in line.split("&"))
        for line in (r22 / "table2.tex").read_text().splitlines()[8:2158]
    ]
    ids = [(row[0], row[3]) for row in records]
    require(len(ids) == len(set(ids)) == 2150, "ambiguous host and Cepheid ID")
    labels = tuple(f"r22_{j:04}_{ids[j][0]}_{ids[j][1]}" for j in indices)
    require(
        all(names[j] == ids[j][0] and ids[j][1].isdigit() for j in indices),
        "row identity",
    )
    hband = [D(records[j][7]) for j in indices]
    require(all(h.as_tuple().exponent == -2 for h in hband), "printed H precision")
    return Panel(
        labels,
        indices,
        design.host,
        tuple(fields[names[j]] for j in indices),
        x[indices, 41],
        np.array(hband, dtype=float),
        x[indices, 43],
        y[indices],
        design.metric,
        raw[indices] * gain,
    )
