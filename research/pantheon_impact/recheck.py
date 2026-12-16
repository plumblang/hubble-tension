"""Reproject and rerun every registered primary domain and supplied witness on the indexed build."""

import argparse
import contextlib
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from campaign import campaign
from input_identity import same_inputs
from reduction import ARMS, MAPPED_COV_PIN, ORDER_PIN, project, read_order
from run import HERE, STUDY, WORKSPACE_PIN, digest, snapshot, write_table

PLUMB = "2c57ef832a1e5e8293961f5b892a61bb356e7b47"
HUBBLE = "0b4d9e94bb842d51e91be30f4d7345544c226ce0"
BUILD = "0.4.0:8819c7f4157c4e79463b1bb262aea8b3c0e8b6230c43423b858b868fa45f8fb0"
REF = HERE / "results"


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


class Runner:
    def __init__(self, plumb, replay):
        self.exe = plumb
        self.sha = digest(plumb)
        self.replay = replay

    def __call__(self, cwd, *args, out=None):
        from triage import read_json

        cmd = [self.exe, "--offline", *args]
        if out:
            if self.replay:
                cmd = [
                    self.exe,
                    "--offline",
                    "replay",
                    out,
                    "--target",
                    args[1],
                    "--std",
                    args[args.index("--std") + 1],
                ]
                if "--fix" in args:
                    cmd.extend(["--fix", args[args.index("--fix") + 1]])
            else:
                cmd.extend(["--out", out, "--no-cache", "--json"])
        proc = subprocess.run(
            cmd, cwd=cwd, text=True, capture_output=True, timeout=1800
        )
        if proc.returncode:
            raise ValueError(f"{cmd}: {proc.stderr[-1800:]} {proc.stdout[-900:]}")
        if out:
            obj = read_json(out / "receipt.json")
            env = obj["envelope"]
            if (
                env["build_id"] != BUILD
                or env["execution"]["state"] != "completed"
                or env["compiler_sha256"] != self.sha
                or env["target"] != str(args[1])
                or env["std_lock_sha256"]
                != digest(args[args.index("--std") + 1] / "lock.json")
            ):
                raise ValueError(
                    f"unexpected executable, target or standard library in {out}"
                )
            return obj


def prepare(args, runner):
    work = args.work
    compiler, study = work / "plumb", work / "study"
    if not args.replay:
        snapshot(
            args.source,
            PLUMB,
            compiler,
            "std",
            "reductions/pantheon_plus",
            "reductions/sn_staging.py",
            "reductions/sn_verify.py",
        )
        snapshot(
            STUDY,
            HUBBLE,
            study,
            "baseline",
            "analyses",
            "scripts",
            "plumb.lock",
            "study.plumb",
            "triage_report.json",
            "research/bbn_rates",
            "research/surrogate_errors",
        )
    std = compiler / "std"
    same_inputs(std / "lock.json")
    if digest(study / "plumb.lock") != WORKSPACE_PIN:
        raise ValueError("changed registered workspace")
    sys.path[:0] = [str(compiler / "reductions/pantheon_plus"), str(study / "scripts")]
    import prepare as staging
    import project_pantheon as pp

    os.environ["PLUMB_STD_DATA_DIR"] = str(std)
    runner(study, "lock", "--check", ".")
    runner(compiler, "lock", "--check", "std")
    raw = work / "raw"
    if not args.replay:
        raw.mkdir()
    for _, name, pin in pp.SOURCES:
        if not args.replay:
            shutil.copyfile(args.raw / name, raw / name)
        if digest(raw / name) != pin or digest(args.raw / name) != pin:
            raise ValueError("changed release input " + name)
    data = staging.load(raw)
    q = read_order(HERE.parent / "pantheon_axes/candidate-order.csv", data[0])
    return std, study, data, q


def recheck(args):
    work = args.work
    work.mkdir(parents=True, exist_ok=args.replay)
    for key in list(os.environ):
        if key.startswith("PLUMB_"):
            del os.environ[key]
    os.environ.update(
        PLUMB_BIN=str(args.plumb),
        PLUMB_OFFLINE="1",
        PLUMB_CACHE_DIR=str(work / "cache"),
        PLUMB_RESULT_CACHE_DIR=str(work / "results"),
    )
    for key in (
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "MKL_NUM_THREADS",
        "RAYON_NUM_THREADS",
    ):
        os.environ[key] = "1"
    runner = Runner(args.plumb, args.replay)
    std, study, data, q = prepare(args, runner)
    ref = {r["arm"]: r["std_sha256"] for r in rows(REF / "replay.csv")}
    cov = REF / "mapped_shape_cov.csv"
    if digest(cov) != MAPPED_COV_PIN:
        raise ValueError("different covariance")
    out = work / "receipts"
    libraries = {}
    projection, bins, inputs = [], [], []
    stage = (
        Path(tempfile.mkdtemp(prefix="repeat-", dir=work))
        if args.replay
        else work / "new"
    )
    if not args.replay:
        stage.mkdir()
    for arm in ARMS:
        print(arm, "recomputing both projections")
        scratch = stage / arm
        scratch.mkdir()
        dest = out / arm
        if not args.replay:
            dest.mkdir(parents=True)
        with (
            (scratch / "projection.log").open("x") as log,
            contextlib.redirect_stdout(log),
        ):
            lib, stats, values = project(
                scratch,
                dest,
                std,
                data,
                arm,
                q,
                runner,
                reference_cov=cov,
                replay=args.replay,
            )
        same_inputs(lib / "lock.json", ref[arm])
        libraries[arm] = lib
        projection.append(stats)
        bins.extend(values)
        inputs.append(
            dict(
                arm=arm,
                plumb=PLUMB,
                hubble=HUBBLE,
                compiler_sha256=runner.sha,
                workspace_sha256=WORKSPACE_PIN,
                std_sha256=digest(lib / "lock.json"),
                candidate_order_sha256=ORDER_PIN,
            )
        )
    tables = {"inputs": inputs, "reduction": projection, "bins": bins}
    for name, values in tables.items():
        write_table(stage / (name + ".csv"), values)
    for name in ("bins", "reduction"):
        if (stage / (name + ".csv")).read_bytes() != (
            REF / (name + ".csv")
        ).read_bytes():
            raise ValueError(f"Revised {name} differs from the archive")
    if args.replay and (stage / "inputs.csv").read_bytes() != (
        work / "new" / "inputs.csv"
    ).read_bytes():
        raise ValueError("different replay inputs")
    if args.projection_only:
        return
    results = campaign(study, libraries, out, runner, args.jobs, build=BUILD)
    for name, values in results.items():
        write_table(stage / (name + ".csv"), values)
    for name in ("audits", "summary", "controls"):
        if (stage / (name + ".csv")).read_bytes() != (
            REF / (name + ".csv")
        ).read_bytes():
            raise ValueError(f"Revised {name} differs from the archive")
    old = rows(REF / "replay.csv")
    for before, after in zip(old, results["replay"], strict=True):
        if any(before[k] != after[k] for k in ("arm", "mode", "bodies_sha256")):
            raise ValueError("changed campaign body digest")
    print("All 246 audit bodies, nine controls and five result tables matched")
    if args.replay:
        for file in stage.glob("*.csv"):
            if file.read_bytes() != (work / "new" / file.name).read_bytes():
                raise ValueError("replay changed " + file.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plumb", "source", "raw", "work"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--jobs", type=int, choices=[1, 2], default=2)
    parser.add_argument("--projection-only", action="store_true")
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    for name in ("plumb", "source", "raw", "work"):
        setattr(args, name, getattr(args, name).resolve())
    if any((p / ".git").exists() for p in [args.work, *args.work.parents]):
        parser.error("use an external output folder")
    recheck(args)


if __name__ == "__main__":
    main()
