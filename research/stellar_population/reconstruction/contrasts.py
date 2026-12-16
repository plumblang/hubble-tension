"""Compare the same stellar maps on all 77 calibrator rows and 20 retained bins."""

import argparse
import csv
from pathlib import Path
from string import Template
import sys
from tempfile import TemporaryDirectory

import numpy as np

from blocks import FIXED, NU, Inputs, scores
from direct import check
from order_sensitivity import projections
from release import HERE, read, require
from verify import Replay, interval, verify_claims

sys.path.insert(0, str(HERE.parents[1] / "stellar_joint"))
import joint  # noqa: E402
import native  # noqa: E402


FIELDS = ("scalar", "shape", "marginal_profile", "compressed", "conditional", "full")


def attachment(data, indices, attachments):
    np.testing.assert_array_equal(data.indices, indices)
    index = np.argmax(data.incidence, axis=1)
    np.testing.assert_array_equal(data.incidence, np.eye(len(data.hosts))[index])
    require(
        [(int(r["index"]), r["host"]) for r in attachments]
        == [(i, data.hosts[j]) for i, j in zip(indices, index, strict=True)],
        "host key mismatch",
    )
    return index


def coefficients(path, data, weights, pair):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    require([r["id"] for r in rows] == list(data.hosts), "different host order")
    check("weights", [float(r["weight"]) for r in rows], weights, 5.1e-13)
    for sign, expected in zip((-1, 1), pair, strict=True):
        check(
            "response",
            [float(r["center"]) + sign * float(r["change"]) for r in rows],
            expected,
            1.01e-12,
        )
    return "\n".join(
        f"  | {r['id']} => {i}, {r['center']}, {r['change']}"
        for i, r in enumerate(rows)
    )


def stage(run, name, mapped, p, cal, index, rows, point):
    source = run.work / name
    text = Template((HERE / "contrasts.plumb.in").read_text()).substitute(
        assignment="the forward candidate map" if mapped else "published position",
        rows=rows,
        h=point["little_h"],
        b=point["b"],
        bc=point["bc"],
        mb=point["M_B"],
    )
    with TemporaryDirectory() as tmp:
        root = Path(tmp) / "projection" if run.replay else source
        native.write_observation(root, p, cal, [f"host={i}" for i in index])
        (root / "contrasts.plumb").write_text(text)
        if run.replay:
            for item in root.rglob("*"):
                if item.is_file():
                    require(
                        item.read_bytes()
                        == (source / item.relative_to(root)).read_bytes(),
                        "different contrast input " + item.name,
                    )
        else:
            run.run(source, "lock", ".")
    run.run(source, "lock", "--check", ".")
    body = run.receipt(source, name + "-joint", "check", "contrasts.plumb")
    require(
        body["expectations"] == {"lower": True, "upper": True}, "comparison blocked"
    )
    verify_claims(body, {"lower": "compared", "upper": "compared"})
    findings = body["findings"]
    compared = findings["lower"]["comparison_inputs"]
    for finding in findings.values():
        require(
            finding["comparison_inputs"] == compared
            and compared["units"] == ["mag"]
            and finding["checker_id"] == "gaussian_ldlt"
            and {"regime.frozen_maps", "regime.joint_projection", "stat.joint_gaussian"}
            <= finding["assumptions"]["assumptions"].keys(),
            "observation or assumptions changed",
        )
    return findings


def diagnostic(p, point, offsets):
    h, _, bc, mb, _ = (float(point[k].split()[0]) for k in FIXED)
    z = np.round(p["zbin"], 8)
    prediction = mb + joint.distance_modulus(z, z, (bc + NU) / h**2, 100 * h, 8)
    return joint.contrast_scores(p, p["cal"] - mb - offsets, prediction)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("plumb", "source", "mapped_std", "r22", "pp", "orders", "work"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    require(
        not any((p / ".git").exists() for p in [work, *work.parents]),
        "use external scratch",
    )
    if not args.replay:
        work.mkdir(parents=True)
    data = read(args.r22, args.pp)
    rows, cal, keep, cov = joint.source(args.pp)
    attachments, _, q = joint.inputs(joint.HUBBLE, rows, cal)
    index = attachment(data, cal, attachments)
    libraries = (
        Inputs(args.source.resolve() / "std"),
        Inputs(args.mapped_std.resolve(), mapped=True),
    )
    projected = []
    for arm, order in (("positional", np.arange(1701)), ("q00", q)):
        p = joint.project(rows, cal, keep, cov, order)
        joint.check_projection(arm, p, args.source)
        check(
            "raw calibration",
            p["cal"],
            data.photometry - data.incidence @ data.distances,
            1e-13,
        )
        projected.append(p)

    output = []
    observations = {}
    for name, calibration, pair, point, _ in projections(data):
        mapped = name.startswith("mapped-")
        inp, p = libraries[mapped], projected[mapped]
        run = Replay(args.plumb.resolve(), work, args.replay, inputs=inp)
        check("host weights", p["w"] @ data.incidence, calibration.weights, 1e-12)
        table = coefficients(
            args.orders / name / "responses.csv", data, calibration.weights, pair
        )
        findings = stage(run, name, mapped, p, cal, index, table, point)
        original = findings["lower"]["comparison_inputs"]
        require(
            observations.setdefault(mapped, original) == original, "observation drift"
        )
        for side, response in zip(("lower", "upper"), pair, strict=True):
            values = diagnostic(p, point, response[index])
            expected = scores(inp, calibration.weights @ response, point)
            check("calibrator", values["scalar"], expected["ladder"], 5e-8)
            check("shape", values["shape"], expected["sn_shape"], 5e-8)
            lo, hi = interval(findings[side]["measures"])
            require(
                lo - 2e-8 <= values["full"] <= hi + 2e-8 and hi - lo < 1e-7,
                "joint score",
            )
            output.append([name, side, *(f"{values[k]:.8f}" for k in FIELDS)])
            print(*output[-1])
    require(len(output) == 16 and len(observations) == 2, "incomplete pairs")
    path = work / "contrasts.csv"
    result = [["case", "side", *FIELDS], *output]
    if args.replay:
        with path.open(newline="") as f:
            require(list(csv.reader(f)) == result, "replayed scores changed")
    else:
        with path.open("x", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(result)


if __name__ == "__main__":
    main()
