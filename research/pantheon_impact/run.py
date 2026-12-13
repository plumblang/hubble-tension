"""Recompute the pinned Pantheon+ projections and replay the primary campaign."""

import argparse
import contextlib
import csv
import hashlib
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile


HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
HUBBLE_REV = "7e27230d250b410ac85b7c9ddad283c03547acdc"
PLUMB_REV = "4c304336812c815550d33ce10b65d553af3e6c2b"
BUILD_ID = "0.3.0:1d802613b0f3c8838a8eab049302cac29249fe8be2594d59a8d140c72af34af5"
STD_PIN = "d40d2cebafe3791fdca034af444e29dc9b6d9126cf8ccab3e931b98b1fac0ab9"
WORKSPACE_PIN = "f78c9437a8890466d8653b31864ee8c34662b5cbdb20cf481b1a2a0559d14b58"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def snapshot(repo, rev, dest, *paths):
    raw = subprocess.check_output(["git", "-C", repo, "archive", rev, *paths])
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        archive.extractall(dest, filter="data")


def write_table(path, rows):
    with path.open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(cwd, *args, out=None):
    cmd = [os.environ["PLUMB_BIN"], *args]
    if out:
        cmd.extend(["--out", out, "--json"])
    p = subprocess.run(cmd, cwd=cwd, capture_output=True)
    if p.returncode:
        raise ValueError(f"{' '.join(map(str, cmd))} failed\n{(p.stderr or p.stdout).decode()[:2000]}")
    if out:
        from triage import read_json
        receipt = read_json(out / "receipt.json")
        env = receipt["envelope"]
        if env["build_id"] != BUILD_ID or env["execution"]["state"] != "completed":
            raise ValueError(f"Expected a completed run with Plumb {PLUMB_REV}")
        return receipt


def prepare(work, args):
    compiler, study = work / "plumb", work / "study"
    snapshot(args.source, PLUMB_REV, compiler, "std", "reductions/pantheon_plus",
             "reductions/sn_staging.py", "reductions/sn_verify.py")
    snapshot(STUDY, HUBBLE_REV, study)
    std = compiler / "std"
    if digest(std / "lock.json") != STD_PIN or digest(study / "plumb.lock") != WORKSPACE_PIN:
        raise ValueError("Unexpected archived std or workspace lock")
    for key in list(os.environ):
        if key.startswith("PLUMB_"):
            del os.environ[key]
    os.environ.update(PLUMB_BIN=args.plumb, PLUMB_OFFLINE="1", PLUMB_STD_DATA_DIR=str(std),
                      PLUMB_CACHE_DIR=str(work / "cache"), PLUMB_RESULT_CACHE_DIR=str(work / "results"),
                      HOME=str(work / "home"), TMPDIR=str(work))
    (work / "home").mkdir()
    tempfile.tempdir = str(work)
    run(study, "lock", "--check", ".")
    run(compiler, "lock", "--check", "std")
    sys.path[:0] = [str(compiler / "reductions/pantheon_plus"), str(study / "scripts")]
    import prepare as staging
    import project_pantheon as pp
    from reduction import read_order

    raw = work / "raw"
    raw.mkdir()
    for base, name, pin in pp.SOURCES:
        if args.raw and (args.raw / name).is_file():
            shutil.copyfile(args.raw / name, raw / name)
        elif not args.fetch_missing:
            raise FileNotFoundError(f"Missing {name}. Supply --raw or use --fetch-missing.")
        pp.fetch(raw, base, name, pin)
    source = staging.load(raw)
    q = read_order(args.order, source[0])
    return std, study, source, q


def execute(work, args):
    from reduction import ARMS, ORDER_PIN, project

    std, study, source, q = prepare(work, args)
    out = args.output.resolve()
    out.mkdir()
    projections, bins, locks, libraries = [], [], [], {}
    reference = HERE / "results/mapped_shape_cov.csv" if args.check else None
    for arm in ARMS:
        print(f"Checking the {arm} reduction", flush=True)
        (work / arm).mkdir()
        (out / arm).mkdir()
        with (out / arm / "projection.log").open("x") as log, contextlib.redirect_stdout(log):
            library, stats, rows = project(work / arm, out / arm, std, source, arm, q, run,
                                           reference_cov=reference)
        projections.append(stats)
        bins.extend(rows)
        locks.append(dict(arm=arm, plumb=PLUMB_REV, hubble=HUBBLE_REV,
                          compiler_sha256=digest(Path(args.plumb)), workspace_sha256=WORKSPACE_PIN,
                          std_sha256=digest(library / "lock.json"), candidate_order_sha256=ORDER_PIN))
        libraries[arm] = library
    write_table(out / "inputs.csv", locks)
    tables = {"reduction": projections, "bins": bins}
    if not args.projection_only:
        from campaign import campaign
        tables.update(campaign(study, libraries, out, run, args.jobs))
    for name, rows in tables.items():
        write_table(out / f"{name}.csv", rows)
    if args.check:
        for name in tables:
            path = f"{name}.csv"
            if (out / path).read_bytes() != (HERE / "results" / path).read_bytes():
                raise ValueError(f"Result mismatch: {path}")
        print("All reference tables matched.")
    print(f"Results and full native reports in {out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default=os.environ.get("PLUMB_BIN", "plumb"))
    parser.add_argument("--source", type=Path, default=STUDY.with_name("plumb"),
                        help="Git repository containing the pinned Plumb source commit")
    parser.add_argument("--order", type=Path, default=HERE.parent / "pantheon_axes/candidate-order.csv")
    parser.add_argument("--raw", type=Path, help="read-only directory of source files")
    parser.add_argument("--fetch-missing", action="store_true", help="download missing pins into scratch")
    parser.add_argument("--output", type=Path, required=True, help="new directory outside any repository")
    parser.add_argument("--check", action="store_true",
                        help="verify the archived shape covariance, replay it and compare result tables")
    parser.add_argument("--projection-only", action="store_true", help="stop after the three native reductions")
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        parser.error(f"Cannot find {args.plumb}")
    args.plumb = str(Path(binary).resolve())
    parent = args.output.resolve().parent
    if not parent.is_dir() or args.output.exists() or any((p / ".git").exists() for p in (parent, *parent.parents)):
        parser.error("--output must be a new directory under an existing directory outside any checkout")
    for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                 "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        os.environ[name] = "1"
    sys.dont_write_bytecode = True
    with tempfile.TemporaryDirectory(prefix="pantheon-", dir=parent) as tmp:
        execute(Path(tmp), args)


if __name__ == "__main__":
    main()
