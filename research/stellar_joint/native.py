"""Stage and check the direct 97-coordinate comparison in fresh nested workspaces."""

import argparse
import csv
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import subprocess
from string import Template
import sys

from astropy.io import fits
import numpy as np

import joint


def command(binary, work, env, *args):
    result = subprocess.run(
        [str(binary), *map(str, args)],
        cwd=work,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        raise ValueError(
            f"plumb {' '.join(map(str, args))} failed in {work}:\n"
            + (result.stderr or result.stdout)[:2000]
        )


def write_observation(work, p, cal, coordinates):
    work.mkdir(parents=True)
    data = work / "data"
    data.mkdir()
    items = [
        dict(id=f"pp_{i:04d}", role="joint.calibrator", unit="mag", coordinate=d)
        for i, d in zip(cal, coordinates, strict=True)
    ]
    items.extend(
        dict(
            id=f"pp_disjoint_{i + 1:02d}",
            role="sn.pantheon_disjoint_mb",
            unit="mag",
            coordinate=f"z={z:.8f}",
        )
        for i, z in enumerate(p["zbin"])
    )
    (data / "axes.json").write_text(
        json.dumps(
            dict(schema_version="plumb.axis_manifest/v1", id="axes", items=items),
            separators=(",", ":"),
        )
        + "\n"
    )
    with (data / "values.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "value"])
        writer.writerows(
            (axis["id"], f"{value:.16g}")
            for axis, value in zip(items, np.r_[p["cal"], p["shape"]], strict=True)
        )
    covariance = np.block([[p["cc"], p["cross"]], [p["cross"].T, p["k"]]])
    if not np.array_equal(covariance, covariance.T):
        raise ValueError("Joint covariance is asymmetric")
    fits.writeto(data / "covariance.fits", covariance.astype(">f8"))


def stage(work, arm, x, mask, p, cal):
    write_observation(work, p, cal, (f"d={d}" for d in mask))
    (work / "full.plumb").write_text(
        Template((joint.HERE / "full.plumb.in").read_text()).substitute(
            assignment="release position"
            if arm == "positional"
            else "the single candidate q00 permutation",
            x=x,
        )
    )


def run(
    raw, out, binary, hubble=joint.HUBBLE, plumb=joint.PLUMB, check_reference=False
):
    if out.exists():
        raise FileExistsError(f"Use a fresh output directory: {out}")
    out.mkdir(parents=True)
    rows, cal, keep, covariance = joint.source(raw)
    attachments, profiles, q = joint.inputs(hubble, rows, cal)
    sys.path.insert(0, str(hubble / "research/stellar_residuals"))
    from catalogue import load

    original = load(raw, plumb)
    if original.indices != cal.tolist() or original.names != [
        r["host"] for r in attachments
    ]:
        raise ValueError("Host attachment changed")
    env = os.environ.copy()
    env.update(
        PLUMB_STD_DATA_DIR=str(plumb / "std"),
        PLUMB_OFFLINE="1",
        PLUMB_RESULT_CACHE_DIR=str(out / "cache"),
        OPENBLAS_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="1",
    )
    result = []
    for arm, assignment in (("positional", np.arange(1701)), ("q00", q)):
        p = joint.project(rows, cal, keep, covariance, assignment)
        joint.check_projection(arm, p, plumb, hubble)
        theory_shape = joint.fixed_shape(p["zbin"])
        for profile in profiles:
            case = profile["case"]
            mask = original.mask(case)
            work = out / arm / case
            stage(work, arm, profile["x"], mask, p, cal)
            command(binary, work, env, "lock", ".")
            command(binary, work, env, "lock", "--check", ".")
            command(
                binary,
                work,
                env,
                "check",
                "--locked",
                "full.plumb",
                "--out",
                "runs/full",
                "--json",
            )
            command(binary, work, env, "replay", "runs/full", "--target", "full.plumb")
            receipt = json.loads((work / "runs/full/receipt.json").read_text())
            body = receipt["body"]
            if body["expectations"] != {"full": True}:
                raise ValueError(f"Native comparison blocked: {arm}/{case}")
            bounds = body["findings"]["full"]["measures"]["chi2"]
            lo, hi = map(Fraction, (bounds["lo"], bounds["hi"]))
            numerical = joint.scores(
                p,
                np.array(mask, float),
                11.25 * np.log10(1 + float(profile["x"])),
                theory_shape,
            )["full"]
            if not (
                float(lo) - 2e-8 <= numerical <= float(hi) + 2e-8
                and float(hi - lo) < 1e-7
            ):
                raise ValueError(
                    f"Native and direct scores differ: {arm}/{case}: {numerical}, {bounds}"
                )
            result.append(
                dict(
                    arm=arm,
                    case=case,
                    direct=f"{numerical:.9f}",
                    native_lo=f"{float(lo):.9f}",
                    native_hi=f"{float(hi):.9f}",
                    lock_sha256=hashlib.sha256(
                        (work / "plumb.lock").read_bytes()
                    ).hexdigest(),
                    body_sha256=receipt["envelope"]["body_sha256"],
                )
            )
    with (out / "native.csv").open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    if check_reference:
        frozen = joint.table(joint.HERE / "native_expected.csv")
        keys = ("arm", "case", "direct", "lock_sha256", "body_sha256")
        if [{key: row[key] for key in keys} for row in result] != [
            {key: row[key] for key in keys} for row in frozen
        ]:
            raise ValueError(
                "Native output differs from the frozen released-binary reference"
            )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--plumb", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=joint.PLUMB)
    parser.add_argument("--hubble", type=Path, default=joint.HUBBLE)
    parser.add_argument(
        "--check-reference",
        action="store_true",
        help="compare locks and receipt bodies with the released-binary reference",
    )
    args = parser.parse_args()
    result = run(
        args.raw, args.out, args.plumb, args.hubble, args.source, args.check_reference
    )
    print(f"Checked {len(result)} fresh native 97-coordinate comparisons in {args.out}")


if __name__ == "__main__":
    main()
