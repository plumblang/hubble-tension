"""Stage or strictly replay the marginal Pantheon+ check and original fixed audits."""

import argparse
import csv
from fractions import Fraction as F
import io
import json
from pathlib import Path
import shutil
from string import Template
from tempfile import TemporaryDirectory

from astropy.io import fits
import numpy as np

from catalogue import (
    FIELDS,
    HERE,
    PINS,
    SCREEN,
    STEPS,
    decimal,
    load,
    profile_table,
    source,
    standard,
)
from metric import M_B, brightening
from orders import (
    CLAIMS,
    analyze,
    attachment_table,
    change_table,
    contrast_table,
    order_table,
    wide_bounds,
)
from patterns import pattern_table
from minimax import minimax_results
from run import DEFAULT_SOURCE, execute, use_data
from stage import axis
from study import BACKGROUND, BUDGETS, LADDER

MODELS = {
    "uniform_model": HERE.parent / "stellar_calibration/models.plumb",
    "models": SCREEN / "models.plumb.in",
    "examples": SCREEN / "examples.plumb.in",
}
CASES = {
    "uniform": ("uniform_model", "screened", "screened", "consistent"),
    "sharp": ("models", "matched", "host_step", "consistent"),
    "weak": ("examples", "weak", "weak_step", "unaffected"),
    "first": ("examples", "first", "first_step", "contradicted"),
    "wide": ("examples", "wide", "wide_step", "unaffected"),
}


def header(order, assignment, table, count):
    return Template((HERE / "calibrators.plumb.in").read_text()).substitute(
        order=order,
        assignment=assignment,
        columns=",".join(["Dimensionless"] * count),
        table=table,
    )


def fit_block(name, correction, extra):
    return Template((HERE / "fit.plumb.in").read_text()).substitute(
        name=name, correction=correction, extra=extra
    )


def module(order, assignment):
    blocks = []
    for name in STEPS:
        extra = "" if name == "unshifted" else ", regime.response"
        correction = name
        if name in FIELDS:
            extra += ", ontology.threshold"
            correction = f'{name}(values["{name}"])'
        blocks.append(fit_block(name, correction, extra))
    return header(order, assignment, "values", len(FIELDS)) + Template(
        (HERE / "profiles.plumb.in").read_text()
    ).substitute(checks="\n".join(blocks))


def limiting_module(name, limit):
    placement = (
        f"Start from {limit.tag} and permute the two covariance axes within ties "
        "in the same host to maximize the change from a uniform shift."
    )
    blocks = [
        fit_block("unshifted", "unshifted", ", regime.selection"),
        fit_block(
            "selected",
            'selection(values["environment"])',
            ", regime.selection, regime.response, ontology.threshold, regime.rematch",
        ),
    ]
    return header(name, placement, name, 1) + Template(
        (HERE / "minimax.plumb.in").read_text()
    ).substitute(
        field=limit.field,
        numerator=limit.factor.numerator,
        denominator=limit.factor.denominator,
        base_x=limit.base_x,
        cut=decimal(limit.cut, 8),
        checks="\n".join(blocks),
    )


def write_table(path, data, tags, columns):
    with path.open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "m_b_corr", "CEPH_DIST", *columns])
        for tag, row, h in zip(tags, data.rows, data.names, strict=True):
            fields = [column[h] for column in columns.values()]
            if any((v * 10**8).denominator != 1 for v in fields):
                raise ValueError("inexact field transcription")
            writer.writerow(
                [
                    tag,
                    row["m_b_corr"],
                    row["CEPH_DIST"],
                    *(decimal(v, 8) for v in fields),
                ]
            )


def stage(work, data, orders, limits):
    work.mkdir(parents=True)
    folder = work / "data"
    folder.mkdir()
    for name, path in MODELS.items():
        shutil.copyfile(path, work / f"{name}.plumb")
    tags = [f"pp_{i:04d}_{h}" for i, h in zip(data.indices, data.names, strict=True)]
    axis(folder, "curves", tags, "curve.adjusted")
    axis(folder, "parameter", ["intercept"], "curve.absolute")
    write_table(folder / "values.csv", data, tags, data.places)
    for name, limit in limits.items():
        write_table(folder / f"{name}.csv", data, tags, {"environment": limit.places})
        fits.writeto(folder / f"{name}.fits", limit.covariance.astype(">f8"))
        (work / f"{name}.plumb").write_text(limiting_module(name, limit))
    fits.writeto(folder / "design.fits", np.ones((1, len(tags)), dtype=">f8"))
    axis(
        folder,
        "components",
        ["ones", "scaled_y", "active", "fixed", "matched"],
        "curve.item",
        "Dimensionless",
    )
    for tag, order in orders.items():
        fits.writeto(folder / f"{tag}.fits", order.cov.astype(">f8"))
        placement = (
            "Attach both covariance axes by release position."
            if tag == "positional"
            else (
                f"Use the candidate covariance on both axes with mixed ties 11/12 and 84/85 flipped according to bits {tag[1:]}. This representative order is a sensitivity test."
            )
        )
        (work / f"{tag}.plumb").write_text(
            module(tag, placement) + wide_bounds(data, order, folder)
        )


def verify_workspace(binary, work, data, orders, limits, replay):
    with TemporaryDirectory() as tmp:
        staged = Path(tmp) / "expected" if replay else work
        stage(staged, data, orders, limits)
        shutil.copyfile(HERE / "reviewed.lock", staged / "plumb.lock")
        if replay:
            for path in staged.rglob("*"):
                rel = path.relative_to(staged)
                if path.is_file() and (work / rel).read_bytes() != path.read_bytes():
                    raise ValueError(f"{rel} differs from fresh staging")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")


def record(binary, work, replay, name, target, case=None):
    path = "runs/" + name
    if replay:
        execute(binary, work, "replay", path, "--target", target)
    elif case:
        execute(
            binary, work, "audit", "--locked", target, "--case", case, "--out", path
        )
    else:
        execute(binary, work, "check", "--locked", target, "--out", path)
    item = json.loads((work / path / "receipt.json").read_bytes())
    if item["envelope"]["target"] != target:
        raise ValueError(f"wrong target for {name}")
    if case and item["body"]["audit_summary"]["experiment"]["name"] != case:
        raise ValueError(f"wrong experiment for {name}")
    return item


def enclosed(native, bounds):
    low, high = map(F, (native["lo"], native["hi"]))
    lo, hi = bounds
    if not (low <= lo <= hi <= high and high - low < F("1e-8")):
        raise ValueError(
            f"unverified fit interval [{float(low)}, {float(high)}] at {float(lo)}"
        )


def verify_profiles(body, estimates, selected_step=None):
    selected = selected_step is not None
    names = (
        {"threshold_equality", "selection_cap"}
        if selected
        else CLAIMS
        | {
            "threshold_equality",
            "wide_is_uniform",
            "outside_grid",
            "reused_summary",
        }
    )
    names.update(
        f"{kind}_{name}" for name in estimates for kind in ("profile", "fixed")
    )
    if set(body["findings"]) != names or body["expectations"] != dict.fromkeys(
        names, True
    ):
        raise ValueError("missing or failed profile obligations")
    if not selected:
        overlap = body["findings"]["reused_summary"]
        if overlap["measures"]["overlap.class"] != "Duplicate":
            raise ValueError("expected repeated calibrator data")
    for name, estimate in estimates.items():
        key = "profile_" + name
        factor = body["emitted"][key]
        if factor["dof"] != 76 or factor["axes"] != [
            {"id": "intercept", "role": "curve.absolute", "unit": "mag"}
        ]:
            raise ValueError("wrong fit, dimension or row count")
        for finding in (key, "fixed_" + name):
            ledger = body["findings"][finding]["assumptions"]["assumptions"]
            if (
                not {
                    "regime.assignment",
                    "regime.retained",
                    "stat.calibrators",
                    "calibration.pantheon_cepheid_distances",
                    "calibration.sn_standardization",
                }
                <= ledger.keys()
            ):
                raise ValueError("missing calibration or ordering premise")
            if ("regime.selection" in ledger) != selected or (
                "regime.rematch" in ledger
            ) != (name == "selected"):
                raise ValueError("wrong selection or rematching premise")
            if ("ontology.threshold" in ledger) != (
                name in FIELDS or name == "selected"
            ) or ("regime.response" in ledger) != (name != "unshifted"):
                raise ValueError("wrong response premise")
        step = selected_step if name == "selected" else brightening(STEPS[name])
        scores = estimate.scores(step)
        enclosed(factor["mean"][0], scores.mean)
        enclosed(factor["cov_stat"][0][0], (estimate.variance,) * 2)
        enclosed(factor["chi2_min"], scores.profile)
        enclosed(body["findings"]["fixed_" + name]["measures"]["chi2"], scores.fixed)


def audit_scores(root, data, estimates):
    mean = F(
        standard(root, "pantheon_calibrator_mean.json")["rows"][0]["values"]["value"]
    )
    path = "pantheon_calibrator_cov.csv"
    var = F(source(root / "std/data" / path, PINS[path])[0])
    original = estimates["unshifted"]
    if abs(original.mean - mean) > F("5e-11") or abs(original.variance - var) > F(
        "5e-15"
    ):
        raise ValueError("released summary differs from the reduction")
    pairs = data.pairs
    d = np.array(
        [
            float(r["mu_ceph_r24_printed"]) - 0.001 - float(r["mu_trgb_f115w"])
            for r in pairs.values()
        ]
    )
    cov = (
        np.diag(
            [
                float(r["sigma_ceph_h0dn_host"]) ** 2 + float(r["sigma_trgb_host"]) ** 2
                for r in pairs.values()
            ]
        )
        + 2 * 0.025**2
    )
    for name in CASES:
        x = float(STEPS[name])
        step = brightening(STEPS[name])[0]
        score = (M_B + estimates[name].weight * step - mean) ** 2 / var
        tip = 2.5 * np.log10((1 - 0.04663 * (1 + x) ** 8.389) / (1 - 0.04663))
        residual = d - np.array([h in data.active[name] for h in pairs]) * (
            tip - float(step)
        )
        yield name, float(score), float(residual @ np.linalg.solve(cov, residual))


def verify_audit(item, name, primary, expected):
    _, _, theory, paired = CASES[name]
    scope = "std.cosmology.expansion" if primary else "std.cosmology.same_host"
    fixed = {"x": STEPS[name]}
    if primary:
        fixed.update(BACKGROUND)
    body = item["body"]
    summary = body["audit_summary"]
    domain = summary["tested_domain"]
    status = "accommodation" if primary else paired
    if (
        item["envelope"]["audit"]["scope"] != scope
        or domain["theory"] != theory
        or domain["fixed"] != fixed
        or domain["kind"] != ("fixed_point" if primary else "fixed_slice")
        or summary["status"] != status
        or summary["coverage"] != "complete"
        or summary["empirical"]
        != ("conflict" if status == "contradicted" else "agreement")
        or summary["study_admission"]["status"] != "within_limits"
    ):
        raise ValueError(f"unexpected {name} audit in {scope}")
    key = "global_joint" if primary else "paired_hosts"
    measures = body["findings"][scope + "::" + key]["measures"]
    if primary:
        scores = {
            k.removesuffix(".chi2.hi"): F(v)
            for k, v in measures.items()
            if k.endswith(".chi2.hi")
        }
        if set(scores) != set(BUDGETS) or any(
            not 0 <= scores[k] <= v for k, v in BUDGETS.items()
        ):
            raise ValueError("missing or failed primary budget")
        actual = scores[LADDER]
    else:
        lo, actual = [F(measures["chi2_min"][s]) for s in ("lo", "hi")]
        if not (
            0 <= lo <= actual
            and (lo > 18 if status == "contradicted" else actual <= 18)
        ):
            raise ValueError("unexpected paired score")
    np.testing.assert_allclose(float(actual), expected, atol=1e-10, rtol=0)
    return status, f"{float(actual):.8f}"


def residuals(data, estimates):
    out = io.StringIO()
    table = csv.writer(out, lineterminator="\n")
    table.writerow(
        [
            "case",
            "index",
            "CID",
            "IDSURVEY",
            "host",
            "step_mag",
            "profile_residual_mag",
            "fixed_residual_mag",
        ]
    )
    for name, estimate in estimates.items():
        step = brightening(STEPS[name])
        low, high = estimate.scores(step).mean
        for i, row, h, y in zip(
            data.indices, data.rows, data.names, data.y, strict=True
        ):
            a, b = step if h in data.active[name] else (0, 0)
            table.writerow(
                [
                    name,
                    i,
                    row["CID"],
                    row["IDSURVEY"],
                    h,
                    decimal((a, b), 12),
                    decimal((y - b - high, y - a - low), 12),
                    decimal((y - b - M_B, y - a - M_B), 12),
                ]
            )
    return out.getvalue()


def checked_table(name, text):
    if (HERE / name).read_bytes() != text.encode():
        raise ValueError(f"{name} differs from the reviewed results")
    print(text, end="", flush=True)


def run(binary, root, inputs, work, replay):
    use_data(root)
    data = load(inputs, root)
    orders = analyze(inputs, data)
    minima, limits = minimax_results(data, orders)
    verify_workspace(binary, work, data, orders, limits, replay)
    estimates = orders["positional"].full
    table = io.StringIO()
    profile_table(data, estimates, table)
    checked_table("profiles.csv", table.getvalue())
    rows = residuals(data, estimates)
    report = work / "residuals.csv"
    if replay:
        if report.read_bytes() != rows.encode():
            raise ValueError("the per-curve residuals changed")
    else:
        with report.open("x", newline="") as stream:
            stream.write(rows)
    for tag, order in orders.items():
        body = record(binary, work, replay, tag, f"{tag}.plumb")["body"]
        verify_profiles(body, order.full)
    checked_table("orders.csv", order_table(orders))
    checked_table("contrast.csv", contrast_table(data, orders))
    checked_table("changes.csv", change_table(data, orders))
    checked_table("patterns.csv", pattern_table(data, orders))
    checked_table("minimax.csv", minima)
    checked_table("attachments.csv", attachment_table(data, orders, limits))
    for tag, limit in limits.items():
        body = record(binary, work, replay, tag, f"{tag}.plumb")["body"]
        verify_profiles(body, limit.fits, limit.step)
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(
        ["case", "primary_status", "calibrator_chi2", "paired_status", "paired_chi2"]
    )
    for name, primary, paired in audit_scores(root, data, estimates):
        model, tag, _, _ = CASES[name]
        line = [name]
        for kind, score in (("primary", primary), ("paired", paired)):
            item = record(
                binary,
                work,
                replay,
                f"{name}_{kind}",
                model + ".plumb",
                f"{tag}_{kind}",
            )
            line.extend(verify_audit(item, name, kind == "primary", score))
        writer.writerow(line)
    checked_table("compressed.csv", table.getvalue())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
