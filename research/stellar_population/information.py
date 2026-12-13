"""Full-vector information bound for the screened R22 stellar design."""

import argparse
from fractions import Fraction as F
import io
import json
from pathlib import Path
import shutil

from astropy.io import fits
import numpy as np

from anchors import ANCHORS, load, select
from balance import BITS, CONTROL, HERE, HOSTS, require
from influence import integral, system, verify_run
from colour import packed
from geometric import DEFAULT_SOURCE, normal


NAMES = HOSTS + ANCHORS
GRID = 2**30
ALPHA_NUM = 1073546
STEP_NUM = 171799
THRESHOLD = F("-0.17")
SIZE = F("0.005")
Z_SIZE_LO = F("2.575829")
PAIR_CEILING = F("0.005377")


def design(directory):
    sample = select(load(directory), CONTROL + ANCHORS)
    x, full_covariance, retained = system(directory)
    require(np.array_equal(retained[:3130], np.arange(3130)), "R22 row mapping")
    n = len(sample.indices)
    host = np.array([NAMES.index(h) + 1 for h in sample.host], dtype=np.int64)
    period = integral(sample.features[:, 0], BITS).astype(np.int64)
    metal = integral(sample.metal, BITS).astype(np.int64)
    colour = np.rint(sample.features[:, 1] * 100).astype(np.int64)
    np.testing.assert_array_equal(colour / 100, sample.features[:, 1])
    np.testing.assert_array_equal(x[sample.indices, 41], sample.features[:, 0])
    np.testing.assert_array_equal(x[sample.indices, 42], sample.metal)
    require(
        n == 1027
        and tuple(np.bincount(host, minlength=14)[1:])
        == (28, 18, 22, 54, 251, 21, 33, 16, 33, 9, 30, 443, 69)
        and np.all(sample.note[host == 13] == "HST")
        and np.all(sample.sign == np.where(host < 10, 1, -1)),
        "unexpected screened host selection",
    )
    metric = full_covariance[np.ix_(sample.indices, sample.indices)]
    np.testing.assert_array_equal(metric, metric.T)
    target = (host < 10).astype(np.float32)
    step = (THRESHOLD.denominator * metal <= THRESHOLD.numerator * 2**BITS).astype(
        np.int64
    )
    require(
        int(step[target == 1].sum()) == 72 and int(step[target == 0].sum()) == 140,
        "changed metallicity threshold support",
    )
    matrix = np.vstack((np.ones(n), sample.features[:, 0], colour, sample.metal))
    np.testing.assert_array_equal(matrix, matrix.astype(np.float32))
    pair = (ALPHA_NUM * target.astype(np.int64) - 2 * STEP_NUM * step) / GRID
    np.testing.assert_array_equal(pair, pair.astype(np.float32))
    require(F(0) < F(STEP_NUM, GRID) < F("0.00715"), "step amplitude")
    lo = F("0.0146") * F("4.11") / F("4.61591116") - 4 * F("0.003")
    hi = F("0.0146") * F("4.11") / F("4.61591115") - 4 * F("0.003")
    require(0 < lo < hi < F(ALPHA_NUM, GRID), "pair direction or grid")
    require(F(ALPHA_NUM, GRID) - lo < F("0.000000000705"), "pair rounding")
    return sample, host, period, colour, metal, step, metric, matrix, target, pair


def _axis_bytes(name, labels, role, unit="mag"):
    items = [dict(id=tag, role=role, unit=unit, coordinate="") for tag in labels]
    return (
        json.dumps(
            dict(schema_version="plumb.axis_manifest/v1", id=name, items=items),
            separators=(",", ":"),
        )
        + "\n"
    ).encode()


def _fits_bytes(values):
    stream = io.BytesIO()
    fits.writeto(stream, np.asarray(values, dtype=">f4"))
    return stream.getvalue()


def stage(work, data, replay):
    sample, host, period, colour, metal, step, metric, matrix, target, pair = data
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
    template = (HERE / "information.plumb.in").read_bytes()
    module = work / "information.plumb"
    if not replay:
        module.write_bytes(template)
    require(module.read_bytes() == template, "unreviewed information module")
    labels = [f"r22_{i:04d}" for i in sample.indices]
    catalogue = packed(
        "id host period colour metal step",
        zip(labels, host, period, colour, metal, step, strict=True),
    ).encode()
    for name, body in (
        ("catalogue.csv", catalogue),
        ("tracers.json", _axis_bytes("tracers", labels, "screened.star")),
        (
            "catalogue_axis.json",
            _axis_bytes("catalogue_axis", labels, "screened.weights", "Dimensionless"),
        ),
        (
            "coefficients.json",
            _axis_bytes(
                "coefficients",
                ("intercept", "period", "printed_colour_centimag", "metal"),
                "screened.coefficient",
            ),
        ),
        ("matrix.fits", _fits_bytes(matrix)),
        ("metric.fits", _fits_bytes(metric)),
        ("signal.fits", _fits_bytes(target)),
        ("pair.fits", _fits_bytes(pair)),
    ):
        path = folder / name
        if not replay:
            path.write_bytes(body)
        require(path.read_bytes() == body, "unreviewed information data: " + name)


def _interval(measures, expected_dof, low, high):
    require(
        int(measures["dof"]) == expected_dof and F(measures["spd.m"]) > 0,
        "uncertified GLS fit",
    )
    score = measures["chi2_min"]
    lo, hi = F(score["lo"]), F(score["hi"])
    require(low < lo <= hi < high, "wrong GLS information")
    return hi


def power(results):
    require(
        set(results)
        == {
            "unit_projection",
            "pair_projection",
            "support",
            "step_support",
            "direction",
            "no_targets",
            "empty_group",
        },
        "unexpected information checks",
    )
    info = _interval(
        results["unit_projection"]["measures"], 1023, F("693.71057"), F("693.71058")
    )
    pair = _interval(
        results["pair_projection"]["measures"], 1023, F("0.00063390"), F("0.00063392")
    )
    require(normal(Z_SIZE_LO)[1] < 1 - SIZE, "one-sided size bound")
    rows = (
        ("0.048", "1", "0.90150715515", "0", "1.402366", "0.120306"),
        ("0.1538965946", "1", "0.90150715515", "0", "4.496236", "0.972598"),
        ("0.048", "4.11", "4.74158880", "0", "1.095844", "0.069440"),
        ("0.1538965946", "4.11", "4.74158880", "0", "3.513470", "0.825787"),
        ("0.0146", "4.11", "4.61591115", "0", "0.342396", "0.012761"),
        ("0.0146", "4.11", "4.61591115", "0.003", "0.026335", "0.005395"),
    )
    bounds = []
    for c, fresh, old, bias, distance, upper in rows:
        a = F(c) * F(fresh) / F(old) - 4 * F(bias)
        require(
            0 < a and a * a * info < F(distance) ** 2, "direction or distance ceiling"
        )
        require(_normal_power_upper(F(distance)) < F(upper), "power ceiling")
        bounds.append(upper)
    # The staged pair uses exact binary32 dyadics. For the physical all-bright
    # interval, only the target coefficient differs; projection contracts it.
    alpha_lo = F("0.0146") * F("4.11") / F("4.61591116") - 4 * F("0.003")
    delta = F(ALPHA_NUM, GRID) - alpha_lo
    distance = F("0.0251781")
    require(pair < F("0.025178") ** 2 and info < 27**2, "pair norm bound")
    require(F("0.025178") + 27 * delta < distance, "pair rounding bound")
    require(_normal_power_upper(distance) < PAIR_CEILING, "pair power ceiling")
    return bounds, f"{float(PAIR_CEILING):.6f}"


def _normal_power_upper(distance):
    t = Z_SIZE_LO - distance
    return 1 - normal(t)[0] if t >= 0 else normal(-t)[1]


def run(binary, source, directory, work, replay):
    data = design(directory)
    stage(work, data, replay)
    bounds, pair = power(verify_run(work, binary, source, "information", replay))
    print(
        "Verified 1,027 released rows, unit-response information, six power ceilings and a stepped pair ceiling."
    )
    print("Power ceilings:", ", ".join(bounds), "stepped pair:", pair)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.work.resolve(),
        args.replay,
    )
