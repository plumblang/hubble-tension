#!/usr/bin/env python3
"""Generate or replay the deuterium comparison receipts and check conditional bounds."""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from triage import read_json, record_receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if binary is None:
        parser.error(f"Plumb executable not found: {args.plumb}")
    binary = str(Path(binary).resolve())
    with tempfile.TemporaryDirectory() as workspace:
        certificates = ("primat_interpolation", "cold_nede", "joint_floor")
        archived = ("early_dark_energy", "varying_electron_mass", "extra_radiation", "absorber_samples")
        for idea in certificates + archived:
            source = (HERE / f"{idea}.plumb").relative_to(ROOT)
            out = Path(workspace) / idea
            # Keep the original execution mode of the four archived comparisons.
            flags = ["--offline", "--locked"] if idea in certificates else []
            subprocess.run([binary, "check", source, *flags, "--out", out], cwd=ROOT, check=True)
            receipt = read_json(out / "receipt.json")
            expectations = receipt["body"]["expectations"]
            if (not expectations or expectations.keys() != receipt["body"]["findings"].keys()
                    or not all(expectations.values())):
                raise ValueError(f"comparison expectation failed in {idea}")
            if idea in archived:
                record_receipt(out, HERE / "receipts" / idea, receipt, args.check, binary=binary)


if __name__ == "__main__":
    main()
