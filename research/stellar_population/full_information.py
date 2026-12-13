"""Conditional Gaussian power ceilings for all 2,662 planned stellar rows."""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import itertools
from pathlib import Path
import shutil

import numpy as np

import abundance_errors as a
import coincidence as c
from geometric import CONTROL, DEFAULT_SOURCE, interval, normal, responders
from information import (
    SIZE,
    Z_SIZE_LO,
    _axis_bytes,
    _fits_bytes,
    _interval,
    _normal_power_upper,
)
from influence import verify_run


NAME = "full_information"
ROWS = (1027, 2662)
CASES = (
    (1027, "positional", F(0), F("1.095843"), F("0.069439")),
    (1027, "positional", F("0.003"), F("0.779783"), F("0.036244")),
    (1027, "q00", F(0), F("0.342395"), F("0.012761")),
    (1027, "q00", F("0.003"), F("0.026334"), F("0.005394")),
    (2662, "positional", F(0), F("2.000276"), F("0.282459")),
    (2662, "positional", F("0.003"), F("1.423361"), F("0.124565")),
    (2662, "q00", F(0), F("0.624983"), F("0.025538")),
    (2662, "q00", F("0.003"), F("0.048068"), F("0.005740")),
)


@dataclass(frozen=True)
class Sample:
    indices: np.ndarray
    rows: tuple
    matrix: np.ndarray
    metric: np.ndarray
    signal: np.ndarray


def _field_witness(names, field, on):
    """Place the two response levels in one ordered field realization."""
    edges = {h: interval(field[h], F(1)) for h in names}
    breaks = sorted({v for pair in edges.values() for v in pair})
    eps = min(v - u for u, v in itertools.pairwise(breaks)) / (len(names) + 1)
    last = min(breaks) - eps
    chosen = {}
    for group in (on, set(names) - on):
        peak = last + eps
        for h in sorted(group):
            low, high = edges[h]
            chosen[h] = max(low, last + eps)
            c.require(chosen[h] <= high, "field level outside released interval")
            peak = max(peak, chosen[h])
        last = peak
    c.require(
        max(chosen[h] for h in on) < min(chosen[h] for h in set(names) - on),
        "no monotone two-level field realization",
    )
    return chosen


def design(r22, pp, source):
    panels = {n: c.catalogue(r22, n) for n in ROWS}
    full = panels[2662]
    c.require(
        all(full.rows[i] == row for i, row in panels[1027].rows.items()),
        "smaller sample is not nested",
    )
    field = c.read_fields(pp)["potential_0_4"]
    on = responders(field, set(full.names[:-2]))
    c.require(
        len(on) == 32
        and set(c.PANEL) <= on
        and not on & set(CONTROL)
        and not on & set(c.ANCHORS),
        "wrong 32-host response layer",
    )
    _field_witness(tuple(sorted(set(full.names) | set(c.ANCHORS))), field, on)
    x, covariance, retained = c.system(r22)
    np.testing.assert_array_equal(retained[:3130], np.arange(3130))
    hosts, directions = c.directions(pp, source)
    c.require(tuple(hosts) == full.names[:-2], "calibration host order")
    weights = c.weights(full.names, full.rows, c.certified(x, covariance, directions))
    old = {}
    for key, corr, low, high, slope in a.CHECKS:
        amount = sum((weights[key][h] for h in on), F(0))
        c.require(
            low < amount - c.ERROR < amount + c.ERROR < high,
            "old maximizing influence outside certified bracket",
        )
        c.require(
            F(0) < corr / high < corr / low < F(3, 20) and slope in (F(1), F(1, 30)),
            "invalid conditional response amplitude",
        )
        old[key] = (corr, low, high, slope)
    samples = {}
    for n, panel in panels.items():
        indices = np.array(list(panel.rows), dtype=np.int64)
        rows = tuple(panel.rows.values())
        unit = 1 << c.BITS
        matrix = np.array(
            [
                np.ones(n),
                [p / unit for _, p, _, _ in rows],
                [k for _, _, k, _ in rows],
                [z / unit for _, _, _, z in rows],
            ],
            dtype=float,
        )
        signal = np.array([int(h in on) for h, _, _, _ in rows], dtype=float)
        metric = covariance[np.ix_(indices, indices)]
        np.testing.assert_array_equal(matrix[1], x[indices, 41])
        np.testing.assert_array_equal(matrix[3], x[indices, 42])
        for value in (matrix, signal, metric):
            np.testing.assert_array_equal(value, value.astype(np.float32))
        c.require(
            int(signal.sum()) == (476 if n == 1027 else 1982)
            and np.array_equal(metric, metric.T),
            "wrong Gaussian design",
        )
        samples[n] = Sample(indices, rows, matrix, metric, signal)
    return samples, old, on


def stage(work, samples, replay):
    template = (c.HERE / (NAME + ".plumb.in")).read_bytes()
    module = work / (NAME + ".plumb")
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        module.write_bytes(template)
    c.require(module.read_bytes() == template, "unreviewed full information module")
    files = {
        "coefficients.json": _axis_bytes(
            "coefficients",
            ("intercept", "period", "printed_colour_centimag", "metal"),
            "stellar_information.coefficient",
        )
    }
    names = sorted({h for sample in samples.values() for h, _, _, _ in sample.rows})
    codes = {h: i + 1 for i, h in enumerate(names)}
    for n, sample in samples.items():
        stem = "small" if n == 1027 else "full"
        labels = [f"r22_{i:04d}" for i in sample.indices]
        files.update(
            {
                stem + "_tracers.json": _axis_bytes(
                    stem + "_tracers", labels, "stellar_information.star"
                ),
                stem + "_catalogue_axis.json": _axis_bytes(
                    stem + "_catalogue_axis",
                    labels,
                    "stellar_information.design",
                    "Dimensionless",
                ),
                stem + "_catalogue.csv": c.packed(
                    "id host period colour metal active",
                    (
                        (label, codes[h], p, k, z, int(u))
                        for label, (h, p, k, z), u in zip(
                            labels, sample.rows, sample.signal, strict=True
                        )
                    ),
                ).encode(),
                stem + "_matrix.fits": _fits_bytes(sample.matrix),
                stem + "_metric.fits": _fits_bytes(sample.metric),
                stem + "_signal.fits": _fits_bytes(sample.signal),
            }
        )
    for name, body in files.items():
        path = folder / name
        if not replay:
            path.write_bytes(body)
        c.require(
            path.read_bytes() == body, "unreviewed full information data: " + name
        )


def power(results, old):
    c.require(
        set(results)
        == {
            "small_projection",
            "full_projection",
            "support",
            "amplitude",
            "no_active",
            "empty_group",
        },
        "unexpected full information checks",
    )
    info = {
        1027: _interval(
            results["small_projection"]["measures"],
            1023,
            F("693.71057"),
            F("693.71058"),
        ),
        2662: _interval(
            results["full_projection"]["measures"],
            2658,
            F("2311.3271"),
            F("2311.3273"),
        ),
    }
    c.require(info[2662] > 3 * info[1027], "missing additional information")
    c.require(normal(Z_SIZE_LO)[1] < 1 - SIZE, "one-sided size bound")
    ceilings = {}
    for n, key, bias, distance, bound in CASES:
        corr, low, _, _ = old[key]
        amplitude = corr * c.LOW / low - 4 * bias
        c.require(
            0 < amplitude and amplitude * amplitude * info[n] < distance * distance,
            "uncertified pair distance",
        )
        c.require(_normal_power_upper(distance) < bound, "uncertified power ceiling")
        ceilings[n, key, bias] = bound
    return info, ceilings


def run(binary, source, r22, pp, work, replay):
    if not replay:
        c.stage_operator(work / "fit", *c.system(r22))
    c.verify_projection(verify_run(work / "fit", binary, source, "projection", replay))
    samples, old, _ = design(r22, pp, source)
    stage(work / "bounds", samples, replay)
    info, ceilings = power(
        verify_run(work / "bounds", binary, source, NAME, replay), old
    )
    print(
        "Verified 2,662 planned rows, 32 responding hosts, two GLS information values and eight pair ceilings."
    )
    print("Information bounds:", {n: str(v) for n, v in info.items()})
    for key in ("positional", "q00"):
        for bias in (F(0), F("0.003")):
            print(
                key,
                "B=" + str(float(bias)),
                "1027=" + str(float(ceilings[1027, key, bias])),
                "2662=" + str(float(ceilings[2662, key, bias])),
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.work.resolve(),
        args.replay,
    )
