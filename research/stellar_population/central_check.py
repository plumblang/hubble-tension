"""Verify the frozen central-field projections, named audits and their receipts."""

import argparse
import csv
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.special import ndtr, ndtri

import injection as inj

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE / "central"
REDUCTIONS = HERE.parent / "stellar_reductions"
LOCK = "08c67db855b2ce3e0b04542c95425c5074d755f18814c410c788f677c6ae7df8"
PINS = {
    "pairs.csv": "c1c106c7d5988dde365fbc0f81b2c61f009e686a6cf0673f959661e22b4faf57",
    "cepheid_fits.csv": "fdbeb4f250fba270043c8e77bc679370bad2f05583435b51266dbd9d6e630be2",
    "cchp_r24_paired.axes.json": "98f5d098a8d1df1e5eced1dcc2e3e9bca3c9a17f984aceb037194cc012ca4d8e",
    "cchp_r24_paired.table.json": "902b537baf2999a5e0a4006aa714c5068f0900d0f9fe8335d215c55e9a32ba11",
}
PRICE = {
    "stellar": 32,
    "patterned": 24,
    "uniform": 2,
    "step_gravity": 15,
    "step_calibration": 7,
    "swapped": 4,
}
FIXED = {
    "M_B": "-19.3843203 mag",
    "b": "0.022566180909",
    "bc": "0.138646568147",
    "delay": "0.25 Gyr",
    "little_h": "0.690259611819",
}
LADDER = "pantheon_plus_calibrator_mb"
LIMITS = {
    LADDER: 9,
    "pantheon_plus_disjoint_sn": 40,
    "desi_dr2_bao": 25,
    "planck_pr4_camspec_compressed": 9,
    "cooke_2018_dh": 9,
    "aver_2021_yp": 9,
    "moresco_2020_cc15": 25,
    "valcin_2026_gc_age": 9,
}
LABELS = {"primary": "std.cosmology.expansion", "paired": "std.cosmology.same_host"}
CLAIMS = {
    "tabulated_projection",
    "matched_step",
    "field_count",
    "calibrator",
    "tip_information",
}
CONFLICT = {"ignore_shared_anchor", "changed_reduction"}
REFUSAL = {"out_of_grid", "outside_host_panel"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, f"duplicate JSON key {key}")
        out[key] = value
    return out


def read(path):
    return json.loads(path.read_text(), object_pairs_hook=unique)


def rows(path):
    with path.open(newline="") as stream:
        reader = csv.DictReader(stream)
        require(
            len(reader.fieldnames) == len(set(reader.fieldnames)), "duplicate column"
        )
        return list(reader)


def paired_inputs(std):
    for name, pin in PINS.items():
        inj.checked((REDUCTIONS if name.endswith(".csv") else std / "data") / name, pin)
    pairs = rows(REDUCTIONS / "pairs.csv")
    fits = rows(REDUCTIONS / "cepheid_fits.csv")
    widths = rows(WORKSPACE / "data/widths.csv")
    axes = read(std / "data/cchp_r24_paired.axes.json")["items"]
    data = read(std / "data/cchp_r24_paired.table.json")["rows"]
    for i, (r, f, w, a, b) in enumerate(
        zip(pairs, fits, widths, axes, data, strict=True), start=1
    ):
        require(
            r["host"] == f["host"] == w["id"] == a["id"] == b["label"],
            "mismatched paired host",
        )
        require(w["h"] == str(i) and a["coordinate"] == f"h={i}", "wrong host index")
        require(w["a"] == r["a"] and w["b"] == r["b"], "wrong noise")
        fields = (
            "mu_ceph_r24_printed",
            "sigma_ceph_h0dn_host",
            "mu_trgb_f115w",
            "sigma_trgb_host",
        )
        for field, key in zip(fields, ("C", "a", "T", "b"), strict=True):
            require(F(b["values"][field]) == F(r[key]), "wrong paired datum")
        require(
            F(r["C"]) - F(r["T"]) - F(".001") == F(r["d"]), "wrong anchor convention"
        )
    return pairs, fits


def check_projection(r22, pp, std):
    pairs, fits = paired_inputs(std)
    axes = [r["host"] for r in pairs]
    summary, table = inj.diagnostics(r22, pp)
    hosts = [r["host"] for r in table]
    stars, _, k, _ = inj.population(r22)
    _, threshold, active = inj.central_potential(r22, hosts)
    require(threshold == inj.D("-8.31085"), "wrong threshold")
    signal = np.zeros(3215)
    signal[:2150] = np.isin(stars, sorted(active)) * k
    y, x, v, _ = inj.r22_inputs(r22)
    keep = np.r_[0:3130, 3209:3214]
    cols = np.flatnonzero(x[keep].any(axis=0))
    require(set(range(46)) - set(cols) == {42}, "unexpected N4258-only design")
    estimator = inj.WhitenedFit(x[np.ix_(keep, cols)], v[np.ix_(keep, keep)])

    def relative(vector):
        beta = estimator.coefficients(vector[keep])
        return beta[:37] - beta[37]

    nu = relative(signal)
    panel = [hosts.index(h) for h in axes]
    np.testing.assert_allclose(
        relative(y)[panel], [float(r["N4258"]) for r in fits], atol=5.1e-8, rtol=0
    )
    transfer = rows(WORKSPACE / "data/transfer.csv")
    manifest = read(WORKSPACE / "data/hosts.json")["items"]
    coeff = dict(zip(inj.PANEL, inj.T, strict=True))
    coeff.update({h: -inj.U / 2 for h in inj.CONTROL})
    g, x = summary["g_mag"], summary["x"]
    for r, f, s, z in zip(transfer, table, manifest, nu, strict=True):
        h = r["id"]
        require(h == f["host"] == s["id"], "wrong transfer row")
        require(
            F(r["potential"]) == F(f["potential_0_4_central_dex"])
            and int(r["stars"]) == f["r22_cepheids"],
            "wrong potential or count",
        )
        require(
            int(r["index"]) == (axes.index(h) + 1 if h in axes else 0),
            "wrong paired axis",
        )
        values = ("response", "relative", "weight", "panel")
        np.testing.assert_allclose(
            [float(r[k]) for k in values],
            [f["fitted_shift_mag"] / g, z, f["pp_weight"], coeff.get(h, 0)],
            atol=7e-12,
            rtol=0,
        )

    def tip(strength):
        return 2.5 * np.log10((1 - 0.04663 * (1 + strength) ** 8.389) / (1 - 0.04663))

    mask = np.array([float(h in active) for h in axes])
    require(np.flatnonzero(mask).tolist() == [2, 4, 8, 9], "wrong tip set")
    offset = summary["PP_matched_scalar_step_mag"]
    scalar_x = np.expm1(offset * np.log(10) / 11.25)
    prediction = {
        "stellar": mask * tip(x) - g * nu[panel],
        "patterned": -g * nu[panel],
        "uniform": np.full(10, -0.048),
        "step_gravity": mask * (tip(scalar_x) - offset),
        "step_calibration": -mask * offset,
    }
    mean = np.asarray([float(r["d"]) for r in pairs])
    covariance = (
        np.diag([float(r["a"]) ** 2 + float(r["b"]) ** 2 for r in pairs]) + 2 * 0.025**2
    )

    def square(vector):
        return float(vector @ np.linalg.solve(covariance, vector))

    scores = {name: square(mean - p) for name, p in prediction.items()}
    distance = np.sqrt(square(prediction["stellar"] - prediction["patterned"]))
    power = ndtr(distance - ndtri(0.995))
    require(
        0.08814623 < distance < 0.08814624 and 0.0064289 < power < 0.006429,
        "wrong conditional separation",
    )
    print(
        f"tip {tip(x):+.12f} mag, D {distance:.12f}, power {power:.12f} at size 0.005"
    )
    return scores


def verify_claims(body):
    names = CLAIMS | CONFLICT | REFUSAL
    require(
        set(body["findings"]) == names
        and body["expectations"] == dict.fromkeys(names, True),
        "missing or failed expected check",
    )
    for name, item in body["findings"].items():
        result = item["disposition"]
        if name in REFUSAL:
            require(
                result["disposition"] == "blocked"
                and result["reason"] == "domain_violation",
                "wrong refusal",
            )
        else:
            target = "conflict" if name in CONFLICT else "conditional_result"
            require(
                result["disposition"] == "evaluated"
                and result["outcome"]["outcome"] == target,
                "wrong claim outcome",
            )
            if name in CONFLICT:
                require(
                    result["outcome"]["kind"] == "certified_enclosure", "wrong conflict"
                )


def verify_audit(body, theory, scope, scores):
    label = LABELS[scope]
    primary = scope == "primary"
    summary = body["audit_summary"]
    exp = summary["experiment"]
    require(
        body["scope_id"] == label
        and exp
        == {
            "name": theory + "_" + scope,
            "theory": theory,
            "free_parameters": [] if primary else sorted(FIXED),
        },
        "wrong experiment",
    )
    require(
        (summary["status"], summary["empirical"], summary["coverage"])
        == ("consistent", "agreement", "complete"),
        "unexpected scientific result",
    )
    domain = summary["tested_domain"]
    require(
        domain["theory"] == theory
        and domain["kind"] == ("fixed_point" if primary else "declared_domain")
        and domain["fixed"] == (FIXED if primary else {}),
        "wrong parameter point",
    )
    require(
        set(domain["unprobed"]) == (set() if primary else set(FIXED))
        and not any(
            domain[k] for k in ("singletons", "profiled", "whole_box", "constraints")
        ),
        "unexpected search",
    )
    cost = PRICE[theory]
    decision = "rejected" if cost > 12 else "within_limits"
    metrics = summary["complexity"]
    require(
        metrics["numeric_literals"] == metrics["price"] == cost
        and metrics["free_parameters"] == metrics["dropped_assumptions"] == 0,
        "unexpected price",
    )
    limits = summary["study_admission"]
    require(
        limits["status"] == decision
        and len(limits["limits"]) == 2
        and {
            (r["scope"], r["metric"], r["maximum"], r["actual"])
            for r in limits["limits"]
        }
        == {(label, "price", 12, cost), (label, "free_parameters", 4, 0)},
        "wrong study decision",
    )
    findings = body["findings"]
    require(len(findings) == (9 if primary else 1), "incomplete findings")
    for finding in findings.values():
        d = finding["disposition"]
        require(
            d["disposition"] == "evaluated" and d["outcome"]["outcome"] == "compared",
            "missing comparison",
        )
    result = findings[label + ("::global_joint" if primary else "::paired_hosts")]
    measures = result["measures"]
    if primary:
        scores_hi = {
            k[:-8]: F(v) for k, v in measures.items() if k.endswith(".chi2.hi")
        }
        require(
            set(scores_hi) == set(LIMITS)
            and all(0 <= v <= LIMITS[k] for k, v in scores_hi.items()),
            "primary limit failed",
        )
        value = scores_hi[LADDER]
        expected = 8.9487134466 if theory == "swapped" else 8.4349198176
    else:
        value = F(measures["chi2.hi"])
        require(0 <= value <= 18, "paired limit failed")
        expected = scores[theory]
    require(abs(float(value) - expected) < 1e-9, "independent score mismatch")
    return float(value), len(body["open_goals"]), cost, decision


def command(plumb, *args):
    proc = subprocess.run(
        [plumb, "--offline", *args],
        capture_output=True,
        text=True,
        cwd=WORKSPACE,
        timeout=240,
    )
    if proc.returncode:
        raise RuntimeError(proc.stderr or proc.stdout[-2000:])


def run(plumb, r22, pp, std, work, replay):
    inj.checked(WORKSPACE / "plumb.lock", LOCK)
    compiler = digest(plumb)
    scores = check_projection(r22, pp, std)
    command(plumb, "lock", "--check", ".")
    command(plumb, "validate", ".")
    tasks = [("claims", "responses.plumb", None, None)]
    tasks.extend(
        (theory + "_" + scope, "central.plumb", theory, scope)
        for theory in PRICE
        for scope in LABELS
        if (theory, scope) != ("swapped", "paired")
    )
    for name, target, theory, scope in tasks:
        folder = work / name
        if replay:
            command(plumb, "replay", folder, "--target", target)
        else:
            require(not folder.exists(), f"existing output for {name}")
            cmd = ["audit", target, "--case", name] if scope else ["check", target]
            command(plumb, *cmd, "--locked", "--no-cache", "--out", folder)
        receipt = read(folder / "receipt.json")
        env = receipt["envelope"]
        require(
            env["target"] == target
            and env["compiler_sha256"] == compiler
            and env["workspace_lock_sha256"] == LOCK
            and env["execution"]["state"] == "completed",
            "wrong executable, target or lock",
        )
        if scope:
            value, goals, price, decision = verify_audit(
                receipt["body"], theory, scope, scores
            )
            print(f"{name:28} {value:13.9f} {goals:2} open, {price:2}/12 {decision}")
        else:
            verify_claims(receipt["body"])
            print("all nine response checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", required=True, type=Path)
    parser.add_argument(
        "--std",
        default=HERE.parents[2] / "plumb/std",
        type=Path,
        help="Reviewed standard library for input cross-checks",
    )
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    run(
        args.plumb.resolve(),
        args.r22,
        args.pp,
        args.std,
        args.work.resolve(),
        args.replay,
    )


if __name__ == "__main__":
    main()
