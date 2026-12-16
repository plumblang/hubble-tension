"""Verify the calibrator treatment and fixed step in both campaign scopes."""

import argparse
from fractions import Fraction as F
import io
import json
import os
from pathlib import Path
import shutil
import sys

import numpy as np

from calibrators import EDGE, HERE, WEIGHT, inputs, source, summarize
from power_bounds import normal
from run import DEFAULT_SOURCE, execute, receipt
from stage import stage

sys.path.append(str(HERE.parent / "pantheon_impact"))
from input_identity import CURRENT, same_inputs, sha  # noqa: E402

POINTS = {"weak": "0.016", "nominal": "0.032", "matched": "0.03555758158895572"}
BACKGROUND = {
    "M_B": "-19.408 mag",
    "b": "0.02238",
    "bc": "0.1398",
    "delay": "0.25 Gyr",
    "little_h": "0.6834",
}
LADDER = "pantheon_plus_calibrator_mb"
BUDGETS = {
    LADDER: 9,
    "pantheon_plus_disjoint_sn": 40,
    "desi_dr2_bao": 25,
    "planck_pr4_camspec_compressed": 9,
    "cooke_2018_dh": 9,
    "aver_2021_yp": 9,
    "moresco_2020_cc15": 25,
    "valcin_2026_gc_age": 9,
}
PINS = {
    "cchp_r24_paired.axes.json": "98f5d098a8d1df1e5eced1dcc2e3e9bca3c9a17f984aceb037194cc012ca4d8e",
    "cchp_r24_paired.table.json": "902b537baf2999a5e0a4006aa714c5068f0900d0f9fe8335d215c55e9a32ba11",
    "pantheon_calibrator_mean.json": "4080c9fbcdd2ec927fc3d936ff706f72a40ae5a2ba74bd86716eaa30a20093be",
    "pantheon_calibrator_cov.csv": "696d9043d18ad454ba3f0a7bf5ba35b0d29705856754d8c2d1d9da22eaf5c974",
}


def tables(root, controls, full):
    def read(key):
        return json.loads("\n".join(source(root / "std/data" / key, PINS[key])))

    mean = F(read("pantheon_calibrator_mean.json")["rows"][0]["values"]["value"])
    var = F(
        source(
            root / "std/data/pantheon_calibrator_cov.csv",
            PINS["pantheon_calibrator_cov.csv"],
        )[0]
    )
    if abs(full.mean - mean) > F("5e-11") or abs(full.variance - var) > F("5e-15"):
        raise ValueError("calibrator reduction does not match the stored rounding")
    axes = read("cchp_r24_paired.axes.json")["items"]
    rows = read("cchp_r24_paired.table.json")["rows"]
    if len(axes) != 10 or len(rows) != 10:
        raise ValueError("paired sample size changed")
    for i, (axis, row) in enumerate(zip(axes, rows, strict=True), 1):
        if axis["coordinate"] != f"h={i}" or axis["id"] != row["label"]:
            raise ValueError("paired axis mismatch")
    active = np.array([row["label"] not in controls[EDGE] for row in rows])
    np.testing.assert_array_equal(np.flatnonzero(~active) + 1, [2, 4, 6, 8])

    def values(col):
        return np.array([float(row["values"][col]) for row in rows])

    d = values("mu_ceph_r24_printed") - 0.001 - values("mu_trgb_f115w")
    cov = (
        np.diag(values("sigma_ceph_h0dn_host") ** 2 + values("sigma_trgb_host") ** 2)
        + 2 * 0.025**2
    )
    return float(mean), float(var), active, d, cov


def verify_quantiles(fits, alternative=False):
    for p, lo, hi, nominal, reordered in [
        (
            "0.95",
            "1.644853",
            "1.644854",
            ("0.098303", "0.098304"),
            ("0.140685", "0.140686"),
        ),
        (
            "0.99",
            "2.326347",
            "2.326348",
            ("0.146255", "0.146256"),
            ("0.182033", "0.182034"),
        ),
        (
            "0.995",
            "2.575829",
            "2.575830",
            ("0.16381", "0.163811"),
            ("0.197169", "0.197170"),
        ),
    ]:
        low_limit, high_limit = reordered if alternative else nominal
        if not normal(F(lo))[1] < F(p) < normal(F(hi))[0]:
            raise ValueError("uncertified Gaussian quantile")
        full = fits["full"]
        for key, fit in fits.items():
            if key in {"full", "common"}:
                continue
            d = full.mean - fit.mean
            variance = fit.variance - full.variance
            if not (
                d < F(high_limit)
                and 0 < F(hi) ** 2 * variance < (F(high_limit) - d) ** 2
            ):
                raise ValueError(f"{key} violates upper limit at {p}")
            if key == EDGE and (F(low_limit) - d) ** 2 >= F(lo) ** 2 * variance:
                raise ValueError(f"unverified lower limit at {p}")


def verify_fit(body, fit):
    value = body["emitted"]["intercept"]
    if value["dof"] != len(fit.indices) - 1 or value["axes"] != [
        {"id": "host_intercept", "role": "control.intercept", "unit": "mag"}
    ]:
        raise ValueError("wrong fit")
    for field, estimate in [
        (value["mean"][0], fit.mean),
        (value["cov_stat"][0][0], fit.variance),
        (value["chi2_min"], fit.score),
    ]:
        if not F(field["lo"]) <= estimate <= F(field["hi"]):
            raise ValueError(
                f"fit disagrees with independent calculation {float(estimate)}"
            )


def verify_audit(item, case, primary, table):
    summary = item["body"]["audit_summary"]
    domain = summary["tested_domain"]
    fixed = {"x": POINTS[case]}
    if primary:
        fixed.update(BACKGROUND)
    scope = "std.cosmology.expansion" if primary else "std.cosmology.same_host"
    if (
        item["envelope"]["target"] != "models.plumb"
        or item["envelope"]["audit"]["scope"] != scope
        or domain["theory"] != "host_step"
        or domain["fixed"] != fixed
        or domain["kind"] != ("fixed_point" if primary else "fixed_slice")
        or summary["status"] != ("accommodation" if primary else "consistent")
        or summary["empirical"] != "agreement"
        or summary["coverage"] != "complete"
        or summary["study_admission"]["status"] != "within_limits"
    ):
        raise ValueError(f"unverified case {case} in {scope}")
    key = "global_joint" if primary else "paired_hosts"
    finding = item["body"]["findings"][scope + "::" + key]
    assumptions = {s for s in finding["assumptions"]["assumptions"] if ".cand." in s}
    if assumptions != {"ontology.cand.host_screen", "regime.cand.host_response"}:
        raise ValueError("missing conditioning")
    measures = finding["measures"]
    mean, var, active, d, cov = table
    x = float(POINTS[case])
    amplitude = 11.25 * np.log10(1 + x)
    if primary:
        scores = {
            k.removesuffix(".chi2.hi"): F(v)
            for k, v in measures.items()
            if k.endswith(".chi2.hi")
        }
        if set(scores) != set(BUDGETS) or any(
            not 0 <= scores[k] <= v for k, v in BUDGETS.items()
        ):
            raise ValueError("primary cuts changed or failed")
        actual = float(scores[LADDER])
        expected = (-19.408 + float(WEIGHT) * amplitude - mean) ** 2 / var
    else:
        tip = 2.5 * np.log10((1 - 0.04663 * (1 + x) ** 8.389) / (1 - 0.04663))
        residual = d - active * (tip - amplitude)
        expected = residual @ np.linalg.solve(cov, residual)
        actual = float(F(measures["chi2.hi"]))
        if not 0 <= actual <= 18:
            raise ValueError("paired budget failed")
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-10)
    return actual


def run(binary, root, directory, work, replay, alternative=False):
    std = root.resolve() / "std"
    lock = std / "lock.json"
    same_inputs(lock, indexed=sha(lock.read_bytes()) == CURRENT)
    os.environ["PLUMB_STD_DATA_DIR"] = str(std)
    execute(binary, root, "lock", "--check", "std")
    data = inputs(directory, alternative)
    table = io.StringIO()
    estimates = summarize(data, table, alternative)
    expected = HERE / ("alternative.csv" if alternative else "contrasts.csv")
    if table.getvalue() != expected.read_text():
        raise ValueError("contrasts changed")
    verify_quantiles(estimates, alternative)
    reviewed = HERE / ("alternative.lock" if alternative else "reviewed.lock")
    if not replay:
        stage(work, data, estimates, alternative)
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed workspace")
    execute(binary, work, "lock", "--check", ".", "--std", std)
    execute(binary, work, "validate", ".")
    pins = {
        "compiler_sha256": sha(binary.read_bytes()),
        "workspace_lock_sha256": sha(reviewed.read_bytes()),
        "std_lock_sha256": sha(lock.read_bytes()),
    }

    def evaluate(name, target, *selection):
        path = "runs/" + name
        if replay:
            execute(binary, work, "replay", path, "--target", target, "--std", std)
        else:
            action = "audit" if selection else "check"
            execute(
                binary,
                work,
                action,
                target,
                *selection,
                "--locked",
                "--no-cache",
                "--std",
                std,
                "--out",
                path,
            )
        result = json.loads((work / path / "receipt.json").read_bytes())
        env = result["envelope"]
        if (
            any(env[k] != v for k, v in pins.items())
            or env["target"] != target
            or env["execution"]["state"] != "completed"
        ):
            raise ValueError(f"{name}: receipt inputs or execution changed")
        return result

    count = 0
    for name in ["field", *estimates, "limits"]:
        item = evaluate(name, name + ".plumb")
        count += len(receipt(work, name))
        if name in estimates:
            verify_fit(item["body"], estimates[name])
    print(
        f"{count} expectations passed, {len(estimates)} independent intercepts checked",
        flush=True,
    )
    if alternative:
        return
    standard = tables(root, data[4], estimates["full"])
    for case in POINTS:
        for scope in ["primary", "paired"]:
            key = case + "_" + scope
            item = evaluate(key, "models.plumb", "--case", key)
            score = verify_audit(item, case, scope == "primary", standard)
            label = "calibrator" if scope == "primary" else "paired"
            print(f"{case} {label} chi2 {score:.8f}", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument(
        "--alternative",
        action="store_true",
        help="Reassign both covariance axes for a separate calibrator sensitivity check",
    )
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the Plumb binary with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
        args.alternative,
    )
