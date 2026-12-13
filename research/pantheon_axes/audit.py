"""Check all equal-redshift assignments against the pinned metadata."""

import argparse
import csv
import json
from pathlib import Path
import shutil
import subprocess

from order import HERE, N, edge, graph, load, verify


def prepare(work, data, q):
    work.mkdir(parents=True)
    folder = work / "data"
    folder.mkdir()
    shutil.copyfile(HERE / "identity.plumb.in", work / "identity.plumb")
    items = []
    with (folder / "pairs.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "low", "high", "v", "s", "k", "cal", "proposed", "same"])
        for group in data.groups():
            for i in group:
                for j in group:
                    label = f"pair_{i:04d}_{j:04d}"
                    items.append(
                        dict(
                            id=label,
                            role="order.edge",
                            unit="Dimensionless",
                            coordinate="",
                        )
                    )
                    writer.writerow(
                        [label, *edge(data, i, j)[:-1], int(q[i] == j), int(i == j)]
                    )
    doc = dict(schema_version="plumb.axis_manifest/v1", id="pairs", items=items)
    (folder / "pairs.json").write_text(json.dumps(doc, separators=(",", ":")) + "\n")


def run(binary, directory, work, replay):
    data = load(directory)
    q = verify(data)
    if graph(data, q) != (
        0,
        143,
        0,
        [(231, 232), (294, 295), (294, 296), (483, 484)],
    ) or graph(data, list(range(N)))[:3] != (4, 294, 155):
        raise ValueError("unexpected statistical support")
    reviewed = HERE / "reviewed.lock"
    if not replay:
        prepare(work, data, q)
        shutil.copyfile(reviewed, work / "plumb.lock")

    def execute(*args):
        subprocess.run([binary, "--offline", *args], cwd=work, check=True)

    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed axis audit")
    execute("lock", "--check", ".")
    execute("validate", ".")
    if replay:
        execute("replay", "result", "--target", "identity.plumb")
    else:
        execute("check", "--locked", "identity.plumb", "--out", "result")
    record = json.loads((work / "result/receipt.json").read_bytes())
    body = record["body"]
    expected = body["expectations"]
    if (
        record["envelope"]["target"] != "identity.plumb"
        or len(expected) != 5
        or set(expected) != set(body["findings"])
        or any(value is not True for value in expected.values())
    ):
        raise ValueError("wrong target, missing or failed expectation")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
