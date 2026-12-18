"""Exact table comparison and a full inventory of replayed Plumb results."""

import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
KINDS = ("compared", "conditional_result", "conflict", "blocked")
PRODUCTION = 836
ARCHIVED = 153


def unique(pairs):
    x = dict(pairs)
    if len(x) != len(pairs):
        raise ValueError("duplicate JSON key")
    return x


def load(p):
    data = json.loads(p.read_bytes(), object_pairs_hook=unique)
    return data["envelope"]["body_sha256"], data["body"]


def inventory(root):
    # Receipts are validated by the binary when the projects run. This
    # inventory compares the deterministic parts of those checked receipts.
    path = root / "proofs"
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["project", "body_sha256", *KINDS])
    counts = Counter()
    n = 0
    for p in sorted(path.rglob("receipt.json")):
        sha, body = load(p)
        if p.parent.name != "proof" or len(sha) != 64:
            raise ValueError(str(p))
        fields = [f["disposition"] for f in body["findings"].values()]
        kinds = Counter(
            f.get("outcome", {}).get("outcome", f["disposition"]) for f in fields
        )
        if not kinds or set(kinds) - set(KINDS):
            raise ValueError((p, kinds))
        project = str(p.relative_to(path).parents[1])
        writer.writerow([project, sha, *[kinds[k] for k in KINDS]])
        counts.update(kinds)
        n += 1
    print(n, "projects", sum(counts.values()), "findings", dict(counts))
    if n != PRODUCTION:
        raise ValueError("incomplete project set")
    return out.getvalue().encode()


def compare(root):
    if root.resolve() == (HERE / "results").resolve():
        raise ValueError("compare to an independent generated study")
    files = [
        *sorted((HERE / "results").rglob("*.csv")),
        HERE / "results/comparison.html",
    ]
    receipts = sorted((HERE / "native").rglob("receipt.json"))
    if len(files) != 593 or len(receipts) != ARCHIVED:
        raise ValueError("wrong archive size")
    diffs = []
    for paths, base, dest, reader in [
        (files, HERE / "results", root, Path.read_bytes),
        (receipts, HERE / "native", root / "proofs", load),
    ]:
        for src in paths:
            rel = src.relative_to(base)
            candidate = dest / rel
            if not candidate.is_file() or reader(src) != reader(candidate):
                diffs.append(str(rel))
    if (root / "receipts.csv").read_bytes() != inventory(root):
        diffs.append("generated receipts.csv")
    if diffs:
        raise ValueError(("archive differences", diffs))
    print(
        len(files) - 1,
        "tables, comparison HTML and",
        len(receipts),
        "selected receipt bodies and hashes identical",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--inventory", action="store_true")
    a = parser.parse_args()
    if a.inventory:
        if a.out.resolve() == (HERE / "results").resolve():
            raise ValueError("use new output")
        (a.out / "receipts.csv").write_bytes(inventory(a.out))
    else:
        compare(a.out)
