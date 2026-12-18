"""Check exact reproduction against the numerical tables and replayed Plumb archive."""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVES = (
    "boxes",
    "curvature",
    "dr16",
    "envelopes",
    "interpolation",
    "leverage",
    "limit",
    "masers",
    "matches",
    "native",
    "population",
    "repaired",
    "resolution",
    "review",
    "scalar",
    "support",
)


def payload(path):
    receipt = json.loads(path.read_bytes())
    return receipt["envelope"]["body_sha256"], receipt["body"]


def compare(study):
    tables = sorted((HERE / "results").rglob("*.csv"))
    receipts = sorted(p for d in ARCHIVES for p in (HERE / d).rglob("receipt.json"))
    if (len(tables), len(receipts)) != (197, 108):
        raise ValueError("expected 197 archived tables and 108 receipts")
    differences = []
    for paths, base, read in [
        (tables, HERE / "results", Path.read_bytes),
        (receipts, HERE, payload),
    ]:
        for src in paths:
            rel = src.relative_to(base)
            dst = study / rel
            if not dst.is_file():
                differences.append(f"missing {rel}")
            elif read(src) != read(dst):
                differences.append(f"changed {rel}")
    if differences:
        raise SystemExit("\n".join(differences))
    print(
        f"Identical bytes for {len(tables)} tables and matching bodies and hashes for {len(receipts)} Plumb receipts"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "study", type=Path, help="fresh output directory after STAGE=check"
    )
    compare(parser.parse_args().study)
