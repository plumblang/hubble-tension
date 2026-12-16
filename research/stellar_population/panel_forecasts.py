"""Cross-check the historical audit, row statistic and the fresh-bias witnesses."""

from fractions import Fraction as F

import numpy as np
from scipy.special import ndtri

import central_check as old
from panel_information import bounds
from panel_rows import HOSTS, STEP, WEIGHTS, require
from panel_selection import SHARES, weights

PRIMARY = old.LABELS["primary"]
JOINT = PRIMARY + "::global_joint"
WITNESS = "followup::shared_witness"
MODELS = {
    "physical": ("stellar", 38),
    "field_shift": ("step_calibration", 14),
    "common_shift": ("uniform", 8),
    "brightening": ("stellar", 38),
    "same_depth": ("step_calibration", 15),
    "deeper": ("step_calibration", 15),
}
POINT = {k: F(v.split()[0]) for k, v in old.FIXED.items()}


def verify_audit(name, new, historical):
    original, price = MODELS[name]
    require(
        historical["audit_summary"]["tested_domain"]["fixed"] == old.FIXED
        and historical["audit_summary"]["tested_domain"]["theory"] == original,
        "wrong original assignment",
    )
    a = new["audit_summary"]
    require(
        (a["status"], a["empirical"], a["coverage"])
        == ("consistent", "agreement", "complete"),
        "incomplete development fit",
    )
    domain = a["tested_domain"]
    require(
        domain["theory"] == name
        and domain["kind"] == "fixed_point"
        and domain["singletons"] == old.FIXED
        and domain["witness_obligation"] == WITNESS
        and not any(
            domain[k]
            for k in ("fixed", "unprobed", "profiled", "whole_box", "constraints")
        ),
        "different background or new freedom",
    )
    admission = a["study_admission"]
    require(
        admission["status"] == ("rejected" if price > 12 else "within_limits")
        and {
            (v["scope"], v["metric"], v["maximum"], v["actual"])
            for v in admission["limits"]
        }
        == {(PRIMARY, "price", 12, price), (PRIMARY, "free_parameters", 4, 0)},
        "admission changed",
    )
    previous, now = historical["findings"], new["findings"]
    require(
        set(now) == set(previous) | {WITNESS} and len(previous) == 9,
        "missing audit block",
    )

    def science(f):
        return {
            k: v
            for k, v in f["assumptions"]["assumptions"].items()
            if v["kind"] != "parameter_domain"
        }

    for key, prior in previous.items():
        current = now[key]
        for field in ("observed", "disposition", "active_biases"):
            require(prior[field] == current[field], f"changed {key} {field}")
        require(science(prior) == science(current), f"changed premises in {key}")
        # The named case records all five coordinates on every block. The
        # inherited audit records only relevant coordinates on each block.
        before, after = prior["measures"], current["measures"]
        require(
            all(before.get(k) == v for k, v in after.items())
            and all(
                k.startswith(("at.", "witness.")) for k in before.keys() - after.keys()
            ),
            f"changed scores in {key}",
        )
    joint = previous[JOINT]
    require(
        now[JOINT]["measures"] == joint["measures"]
        and now[WITNESS]["measures"]
        == {**joint["measures"], "joint.scopes": "followup," + PRIMARY}
        and now[WITNESS]["observed"] == joint["observed"]
        and now[WITNESS]["disposition"] == joint["disposition"],
        "joint witness differs",
    )


def verify_predictions(coverage, history, role, expected):
    f = coverage["forecast"]
    require(
        coverage["scope"] == "followup"
        and set(coverage["theories"]) == set(expected)
        and set(f["predictions"]) == set(expected)
        and not f["unavailable"]
        and not f["evidence_mismatches"],
        "forecast missing or evidence mismatch",
    )
    for name, value in expected.items():
        original = MODELS[name][0]
        verify_audit(name, coverage["theories"][name], history[original])
        p = f["predictions"][name]
        force = original == "stellar"
        require(
            p["inputs"]
            == (["panel.crossings", "panel.stars"] if force else ["panel.stars"]),
            "lost forecast input",
        )
        require(
            p["role"] == "panel::prospective." + role
            and p["unit"] == ("Dimensionless" if role == "count" else "mag")
            and p["witness_obligation"] == WITNESS
            and not p["biases"],
            "wrong prediction",
        )
        require(
            len(p["points"]) == 1
            and {k: F(v) for k, v in p["points"][0]["parameters"].items()} == POINT,
            "forecast moved off the fitted point",
        )
        require(
            set(p["parameters"]) == set(POINT)
            and all(
                bounds(p["parameters"][k]["outer"]) == (v, v) for k, v in POINT.items()
            ),
            "unfixed coordinate",
        )
        lo, hi = bounds(p["nominal"])
        require(
            (lo, hi) == bounds(p["outer"]) == bounds(p["points"][0]["value"])
            and hi - lo < F("1e-22"),
            "ambiguous prediction",
        )
        if isinstance(value, F):
            require(lo == hi == value, "inexact count or calibration")
        else:
            require(
                abs(float(lo) - value) < 8e-14, f"wrong selected estimator for {name}"
            )
    return f["comparison"]


def verify_rows(plan, data):
    rows = plan["rows"]
    require(tuple(r["label"] for r in rows) == HOSTS, "wrong host order or missing row")
    w = tuple(F(r["weight"]) for r in rows)
    require(w == WEIGHTS, "different host weights")
    row_weights = weights(data.group, np.ones(len(data.group), dtype=bool))
    totals = [F(0) for _ in HOSTS]
    for g, mass in zip(data.group, row_weights, strict=True):
        totals[g] += mass
    require(tuple(totals) == w, "wrong retained row weights")
    require(
        plan["weight_check"] == "feasible"
        and F(plan["variance_factor"]) == sum(c * c for c in w),
        "wrong variance factor",
    )
    common = plan["effects"]["common"]
    require(
        common["loading"] == "0"
        and common["responses"] == ["1"] * len(w)
        and common["bound"] == "1",
        "common shift did not cancel",
    )
    return float(np.array(row_weights, float) @ data.signal)


def verify_overlap(report):
    c = report["power"]["comparison"]
    require(
        c["result"] == "overlap" and report["power"]["test"] is None,
        "no overlap witness",
    )
    target = F(c["value"])
    require(F(".06303225") < target < F(".06303226"), "wrong common target")
    for name, prediction in report["coverage"]["forecast"]["predictions"].items():
        adjustment = c["adjustments"][name]
        require(
            c["point_indices"][name] == 0
            and adjustment["effect:common"] == "0"
            and set(adjustment) == {"effect:common", *("row:" + h for h in HOSTS)},
            "wrong witness",
        )
        lo, hi = bounds(prediction["points"][0]["value"])
        # Check both endpoints. The rule is affine in one and the same centre.
        for centre in (lo, hi):
            total = centre
            for host, w in zip(HOSTS, WEIGHTS, strict=True):
                v = adjustment["row:" + host]
                if isinstance(v, str):
                    change = F(v)
                else:
                    factor = F(v["per_unit_gap"])
                    change = factor * (target - centre)
                    require(
                        bounds(v["range"])
                        == tuple(
                            sorted((factor * (target - lo), factor * (target - hi)))
                        ),
                        "incorrect signed range",
                    )
                require(abs(change) < F(".000239"), "large witness adjustment")
                total += w * change
            require(total == target, "displacements do not reproduce common target")


def verify_study(report, history, data, scenario):
    rival, bias, sigma, verdict = scenario
    plan = report["design"]["forecast"]
    require(
        (plan["role"], plan["unit"], plan["scope"], plan["alternative"], plan["null"])
        == ("prospective.fixed", "mag", "followup", "physical", rival)
        and plan["datasets"] == ["r22"]
        and plan["correlation"] == "independent"
        and plan["repeats"] == 1
        and F(plan["sigma"]) == F(sigma)
        and F(plan["bias"]) == F(bias)
        and plan["size"] == "1/200"
        and plan["power"] == "9/10",
        "different study",
    )
    sample = report["sample"]
    require(
        report["score"] is None
        and sample["status"] == "reused"
        and not sample["unreviewed"]
        and sample["shared_datasets"] == ["r22"]
        and len(sample["observations"]) == 8,
        "development data mistaken for a new test",
    )
    physical = verify_rows(plan, data)
    null = F(STEP) if rival == "field_shift" else F(0)
    raw = verify_predictions(
        report["coverage"], history, "fixed", {"physical": physical, rival: null}
    )
    gap = physical - float(null)
    require(
        raw["result"] == "separated"
        and raw["higher"] == "physical"
        and abs(float(F(raw["gap_lower"])) - gap) < 1e-14,
        "wrong nominal gap",
    )
    p = report["power"]
    require(
        p["verdict"] == verdict
        and p["absolute_weight_sum"] == "2"
        and p["signed_weight_sum"] == "0"
        and F(p["per_model_allowance"]) == 2 * F(bias)
        and abs(float(F(p["row_bias_limits"]["contact"])) - gap / 4) < 1e-14,
        "bias accounting",
    )
    if verdict == "indistinguishable_pair":
        verify_overlap(report)
        print(
            f"{rival} with per-host bias: common target {float(F(p['comparison']['value'])):.12f} mag"
        )
        return
    required = (gap - 4 * float(bias)) / (
        (ndtri(0.995) + ndtri(0.9)) * np.linalg.norm(SHARES)
    )
    sigma_limit = float(F(p["test"]["sufficient_sigma"]))
    n = int(np.ceil((float(sigma) / required) ** 2))
    require(
        p["comparison"]["result"] == "separated"
        and p["test"]["reject_null_if"] == "greater_than"
        and abs(sigma_limit - required) < 1e-13
        and int(p["test"]["minimum_repeats_for_envelopes"]) == n,
        "power mismatch",
    )
    print(
        f"{rival} at sigma {sigma} mag: {verdict}, sufficient sigma {sigma_limit * 1000:.9f} mmag"
    )
