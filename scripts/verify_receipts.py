"""Replay golden findings and expectations, including every standalone audit."""

import argparse
import json
import os
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--std", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    std_args = ["--std", str(args.std.resolve())] if args.std else []
    for receipt in sorted((root / "receipts").glob("*/receipt.json")):
        golden = json.loads(receipt.read_bytes())
        body = golden["body"]
        target = golden["envelope"]["target"]
        calls = [["check", target]]
        if scope := body.get("scope_id"):
            calls.append(["audit", target, "--theory", Path(target).stem, "--scope", scope])
        for call in calls:
            result = subprocess.run(
                [args.plumb, *call, *std_args, "--json"], cwd=root,
                env={**os.environ, "TMPDIR": "/tmp"}, check=True,
                stdout=subprocess.PIPE, text=True,
            )
            report = json.loads(result.stdout)
            if report["diagnostics"] or any(
                report.get(k, {}) != body.get(k, {})
                for k in ("ir_sha256", "findings", "coverage", "expectations", "emitted")
            ):
                raise SystemExit(f"replay differs: {receipt.parent.name} ({call[0]})")
        print(receipt.parent.name, len(body["findings"]), "findings", flush=True)


if __name__ == "__main__":
    main()
