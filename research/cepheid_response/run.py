"""Build a freestanding, locked R22 reduction and check each fixed stellar response."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil
from string import Template
import subprocess
import sys

import numpy as np
from astropy.io import fits

HERE = Path(__file__).resolve().parent
SOURCES = {
    "prepare.py": "e3c13c50a56ca3bed4a40e3fcdfec283a72c7fb2b49883792485fd02eb8e171c",
    "ladder.plumb": "23226b7a44bf0f0581d33844cb1fab5ac2c06f728c7432c87a9ece5f57ccf497",
    "calibrator.plumb": "a52c7b81bf553f535943cc0c2fdf175985cc3929fcc4c244b931817f64aee0aa",
}
CASES = ("uniform_shift", "all_third", "equal_weights", "all_second", "strong_control")


def coefficients(design, path):
    if design.shape != (46, 3215):
        raise ValueError("calibration design must be parameter by equation")
    host = design[:37].sum(axis=0)
    zero = design[38]
    if not np.isin(design[:37], (0, 1)).all() or not np.isin(host, (0, 1)).all():
        raise ValueError("invalid or duplicate host indicator")
    if not np.isin(zero, (0, 1)).all() or not np.isfinite(design[41]).all():
        raise ValueError("invalid Cepheid zero point or period covariate")
    np.testing.assert_array_equal(np.flatnonzero(host * zero), np.arange(2150))
    with path.open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "host", "zero", "log_period"])
        for i, (h, z, p) in enumerate(zip(host, zero, design[41], strict=True)):
            # An exact decimal rendering of the binary32 design coefficient.
            writer.writerow(
                [
                    f"r22_{i:04d}",
                    int(h),
                    int(z),
                    format(float(p), ".150f").rstrip("0").rstrip("."),
                ]
            )


def prepare(work, plumb_source, inputs):
    work.mkdir(parents=True)
    for name, sha in SOURCES.items():
        data = (plumb_source / "reductions" / "shoes_r22" / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(f"{name} differs from Plumb 4c304336")
        (work / name).write_bytes(data)
    subprocess.run([sys.executable, "-I", work / "prepare.py", inputs], check=True)
    coefficients(fits.getdata(work / "data/cal_l.fits"), work / "data/locations.csv")
    shutil.copyfile(HERE / "response.plumb.in", work / "response.plumb")
    template = Template((HERE / "calibration.plumb.in").read_text())
    for name in CASES:
        text = template.substitute(
            case=name,
            premises=""
            if name == "uniform_shift"
            else ", regime.stellar_transfer, regime.crossing_mean",
            distance="conflict declared_budget_exceeded"
            if name == "strong_control"
            else "compared",
        )
        (work / f"{name}.plumb").write_text(text)


def execute(binary, work, *args):
    process = subprocess.run(
        [binary, "--offline", *args], cwd=work, text=True, capture_output=True
    )
    if process.returncode:
        raise RuntimeError(process.stdout + process.stderr)


def run(binary, work):
    execute(binary, work, "lock", ".")
    execute(binary, work, "lock", "--check", ".")
    for name in ("response", "calibrator", *CASES):
        execute(
            binary, work, "check", "--locked", name + ".plumb", "--out", "runs/" + name
        )
        body = receipt(work, name)
        print(
            name,
            {
                k: v["disposition"].get("reason")
                or v["disposition"]["outcome"]["outcome"]
                for k, v in body.items()
            },
            flush=True,
        )


def receipt(work, name):
    return json.loads((work / "runs" / name / "receipt.json").read_text())["body"][
        "findings"
    ]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb", type=Path)
    p.add_argument("--source", type=Path, default=HERE.parents[2] / "plumb")
    p.add_argument("inputs", type=Path)
    p.add_argument("output", type=Path)
    options = p.parse_args()
    binary = shutil.which(str(options.plumb))
    if not binary:
        raise SystemExit("Supply the pinned Plumb executable with --plumb")
    workspace = options.output.resolve()
    prepare(workspace, options.source.resolve(), options.inputs.resolve())
    run(Path(binary).resolve(), workspace)
