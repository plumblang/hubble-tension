"""Measure warm end-to-end primary audits against the registered scientific receipts."""

import argparse
import json
import resource
import shutil
import statistics
import subprocess
import tempfile
import time
from pathlib import Path

from triage import ROOT, read_json


def measure(binary, row, out):
    folder = (ROOT / row["receipt"]).parents[2].relative_to(ROOT)
    args = [binary, "audit", str(folder / "candidate.plumb"), "--scope", row["scope"],
            "--theory", row["theory"], "--out", str(out)]
    if row["case"] == "primary_witness":
        args.extend(["--witness", str(folder / "witness.json")])
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    start = time.monotonic()
    subprocess.run(args, cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    wall = time.monotonic() - start
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = after.ru_utime + after.ru_stime - usage.ru_utime - usage.ru_stime
    receipt = read_json(out / "receipt.json")
    if (receipt["envelope"]["execution"]["state"] != "completed"
            or receipt["envelope"]["body_sha256"] != row["body_sha256"]):
        raise ValueError(f"{folder} {row['case']}: replay differs from registered receipt")
    return wall, cpu


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--repeats", type=int, default=3, help="timed runs after one warm-up per case")
    parser.add_argument("analyses", nargs="*", help="study directories, including baseline; default all")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if binary is None or args.repeats < 1:
        parser.error("a Plumb executable and a positive repeat count are required")
    binary = str(Path(binary).resolve())
    index = read_json(ROOT / "triage_report.json")
    studies = {"baseline": index["baseline"], **index["analyses"]}
    if unknown := set(args.analyses) - studies.keys():
        parser.error(f"unknown studies: {sorted(unknown)}")
    with tempfile.TemporaryDirectory() as tmp:
        for study in args.analyses or studies:
            for row in studies[study]:
                if row["case"] not in {"primary_box", "primary_witness"}:
                    continue
                out = Path(tmp) / study / row["case"]
                measure(binary, row, out / "warmup")
                timings = [measure(binary, row, out / str(i)) for i in range(args.repeats)]
                wall, cpu = zip(*timings, strict=True)
                print(json.dumps({
                    "study": study, "case": row["case"], "status": row["status"],
                    "body_sha256": row["body_sha256"], "wall_s": wall, "cpu_s": cpu,
                    "wall_p50_s": statistics.median(wall),
                }), flush=True)


if __name__ == "__main__":
    main()
