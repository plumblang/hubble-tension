"""Bound the crossing ambiguity at fixed calibration and test the resulting precision."""

import argparse
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.special import ndtr, ndtri

import crossing_controls
from crossing_rows import (
    ALL_PLATEAU,
    COUNT,
    PLATEAU,
    ROUNDING,
    SLOPE,
    SRC,
    STEP,
    TARGET,
    calibration_error,
    clip,
    design,
    packed,
    require,
    sources,
)
from geometric import normal, quantile
from influence import FLOOR, scales
from information import SIZE, Z_SIZE_LO, _normal_power_upper
from panel_check import Run, output
from panel_information import bounds
from panel_rows import HOSTS, WEIGHTS, inj

LOCK = "13c6c3116915598be63c3e60ecc8a20cee6816824cffbc62ac16a0fdb10a2f7a"
CHECKS = set(
    """field_mask second_grid third_grid discrete_choices conditional_means
    whole_sample strength_range no_response normalizations pivotal_rows individual_floor
    population_floor individual_ceiling population_ceiling full_ceiling same_floor_for_means
    common_host sufficient_precision coefficient_bounds every_allocation""".split()
)
# Distance ceilings include the movement from rounding the tracks and transfer.
BOUNDS = {
    "individual": (F(".27425"), F(".01068")),
    "population": (F(".00376"), F(".005055")),
    "all": (F(".00404"), F(".005060")),
    "third": (F(".11061"), F(".006847")),
}


def constraints(items, controls=False):
    checked = CHECKS
    refused, conflict, kind = "no_response", "same_floor_for_means", "exact_witness"
    if controls:
        checked = {
            "absent_span",
            "control_rows",
            "directed_pairs",
            "slope_cancellation",
            "weight_bounds",
            "remains_separated",
            "independent_slope_witness",
            "survives_host_slope",
        }
        refused, conflict, kind = (
            "absent_span",
            "survives_host_slope",
            "certified_enclosure",
        )
    require(set(items) == checked, "missing constraint")
    for name, item in items.items():
        state = item["disposition"]
        if name == refused:
            require(
                state["disposition"] == "blocked"
                and state["reason"] == "domain_violation",
                "missing refusal",
            )
        elif name == conflict:
            require(
                state["outcome"]["outcome"] == "conflict"
                and state["outcome"]["kind"] == kind,
                "missing conflict",
            )
        else:
            require(state["outcome"]["outcome"] == "conditional_result", name)


def checked_score(item, key, value):
    require(item["disposition"]["outcome"]["outcome"] == "compared", key)
    m = item["measures"]
    a, b = bounds(m[key])
    require(
        0 < a <= b and b - a < F("1e-11") and abs(float((a + b) / 2) - value) < 1e-12,
        "QR distance",
    )
    return b


def power_bound(mode, score, variance):
    distance, cap = BOUNDS[mode]
    # ||V^(-1/2)e||^2 <= ||D e||^2 / m for the certified D V D >= m I.
    require(
        variance < F("0.000058") ** 2 and score < (distance - F("0.000058")) ** 2,
        "rounding exhausts distance margin",
    )
    require(_normal_power_upper(distance) < cap, "power bound")
    return cap


def inputs(r22, d):
    _, _, second, third = inj.population(r22)
    x = d.system
    unrounded = {
        "individual": np.where(d.assigned, second, third),
        "population": clip(second, third, PLATEAU / SLOPE),
        "all": clip(second, third, ALL_PLATEAU / SLOPE),
        "third": third,
    }
    for mode, coeff in unrounded.items():
        col = "all_hosts" if mode == "all" else mode
        intended = d.examples[col] if mode != "third" else d.third * d.active
        a, b = np.zeros((2, len(x.keep)))
        a[:COUNT] = intended / SLOPE
        b[:COUNT] = coeff * d.active
        require(max(abs(a - b)) < 1 / SLOPE, "track rounding mismatch")
        yield mode, a, b, intended


def refit(r22, d, items):
    require(
        set(items)
        == {"common_third"}
        | {prefix + "_" + m for m in BOUNDS for prefix in ("direct", "refit")},
        "missing comparison",
    )
    require(
        items["common_third"]["disposition"]["outcome"]["outcome"]
        == "conditional_result",
        "common third",
    )
    require(normal(Z_SIZE_LO)[1] < 1 - SIZE, "critical value")
    quantile(F("2.80703376"), F("2.80703377"), F(".9975"))
    quantile(F("1.28155156"), F("1.28155157"), F(".9"))
    x = d.system
    s = scales(x.x, x.v)
    variance = sum(q * q for q in s[:COUNT]) * ROUNDING**2 / FLOOR
    fit = inj.WhitenedFit(x.x, x.v)
    positional = np.array(d.weights, float)
    active = np.zeros(len(x.keep))
    active[:COUNT] = d.active
    field = float(TARGET) / (positional @ fit.coefficients(active)[:37])
    require(abs(field - float(STEP)) < 5e-13, "QR normalization")
    names = np.array(x.names)
    summary, by_host = [], []
    for mode, approx, raw, integers in inputs(r22, d):
        gain = float(TARGET / d.response(integers))
        physical = float(TARGET) / (positional @ fit.coefficients(raw)[:37])
        nominal = approx * gain - active * float(STEP)
        signal = raw * physical - active * field
        require(max(abs(signal - nominal)) < float(ROUNDING), "grid error")
        require(
            abs(positional @ fit.coefficients(signal)[:37]) < 1e-13,
            "old calibration changed",
        )
        direct, projected = fit.whiten(nominal), fit.residual(nominal)
        cmp = items["direct_" + mode]
        reg = items["refit_" + mode]
        hi = checked_score(cmp, "chi2", direct @ direct)
        checked_score(reg, "chi2_min", projected @ projected)
        m = reg["measures"]
        require(
            F(m["spd.m"]) >= FLOOR and int(m["dof"]) == 3093, "uncertified covariance"
        )
        require(
            {k[5:] for k in m if k.startswith("qhat.")} == set(x.columns[:45]),
            "fit axes",
        )
        for label, val in zip(x.columns[:45], fit.coefficients(nominal), strict=True):
            low, up = map(float, bounds(m["qhat." + label]))
            require(low - 1e-12 <= val <= up + 1e-12, "QR coefficient")
        cap = power_bound(mode, hi, variance)
        distance = np.linalg.norm(fit.whiten(signal))
        likelihood_power = ndtr(distance - ndtri(0.995))
        require(likelihood_power < float(cap), "Gaussian power")
        change = fit.coefficients(signal)[:37]
        avg = {h: signal[:COUNT][names == h].mean() for h in x.hosts[:37]}
        for h, offset in zip(x.hosts[:37], change, strict=True):
            by_host.append((mode, h, f"{1000 * avg[h]:.9f}", f"{1000 * offset:.9f}"))
        gap = sum(float(w) * avg[h] for h, w in zip(HOSTS, WEIGHTS, strict=True))
        values = (
            10 ** (physical / 2.5) - 1,
            1000 * max(abs(signal[:COUNT][d.panel])),
            1000 * max(abs(signal)),
            1000 * gap,
            1000 * max(abs(change)),
            distance,
            np.linalg.norm(fit.residual(signal)),
            likelihood_power,
            float(cap),
        )
        summary.append((mode, *(f"{v:.11f}" for v in values)))
        print(
            f"{mode}  maximum panel difference {values[1]:.9f} mmag, power below {100 * float(cap):.4f}%"
        )
    for i, j, sd in [(1852, 1851, 708.195434), (1851, 1732, 529.635835)]:
        value = 1000 * np.sqrt(x.v[i, i] + x.v[j, j] - 2 * x.v[i, j])
        require(abs(value - sd) < 1e-6, "contrast variance")
    return {
        "summary.csv": packed(
            "mode enhancement panel_max_mmag all_max_mmag panel_gap_mmag "
            "refit_max_mmag distance refit_distance power power_upper",
            summary,
        ),
        "hosts.csv": packed("mode host arithmetic_mmag refit_mmag", by_host),
    }


def run(binary, r22, pp, std, work, replay):
    require(__debug__, "enable Python checks")
    exp = Run(binary, std, work, replay, lock=LOCK)
    if not replay:
        (exp.source / "data").mkdir(parents=True)
    output(
        exp.source / "plumb.lock",
        inj.checked(SRC / "reviewed.lock", LOCK).read_bytes(),
        replay,
    )
    d = design(r22, pp)
    calibration_error(d)
    for path, data in sources(d):
        output(exp.source / path, data, replay)
    exp.execute("lock", "--check", ".")
    exp.execute("validate", ".", local_std=False)
    constraints(exp.check("constraints"))
    constraints(exp.check("controls"), controls=True)
    output(work / "controls.csv", crossing_controls.report(d.sample).encode(), replay)
    for path, rows in refit(r22, d, exp.check("comparison")).items():
        output(work / path, rows.encode(), replay)
    print("Both crossing regimes verified. Development inputs only.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for k in ("r22", "pp", "work"):
        parser.add_argument(k, type=Path)
    parser.add_argument("--plumb", type=Path, required=True)
    parser.add_argument("--std", type=Path, required=True)
    parser.add_argument("--replay", action="store_true")
    a = parser.parse_args()
    run(
        a.plumb.resolve(),
        a.r22.resolve(),
        a.pp.resolve(),
        a.std.resolve(),
        a.work.resolve(),
        a.replay,
    )
