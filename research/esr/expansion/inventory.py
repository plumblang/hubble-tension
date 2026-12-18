"""Inventory the locked library. Discovery is structural, never a passed observation."""

import json
from pathlib import Path
import tempfile

from audits import call, generate_files, cases
from observations import options, write, unique, STD_SHA
from search import Study


def extra(p):
    p.add_argument("--binary", type=Path, required=True)


def inventory(root, binary, out):
    def run(*args):
        return json.loads(
            call(root, binary, *args, "--offline", "--json"), object_pairs_hook=unique
        )

    entries = []
    counts = []
    open_rows = []
    scopes = run("list", "scopes")

    def record(name, doc):
        if doc["std_lock_sha256"] != STD_SHA or doc["evaluated"] or doc["warnings"]:
            raise ValueError((name, doc["warnings"]))
        (group,) = doc["theories"]
        candidates = group["candidates"]
        scope = doc.get("scope")
        checks = scope["checks"] if scope else {}
        gaps = scope["open"] if scope else {}
        counts.append(
            [
                name,
                doc["modules"],
                doc["observation_count"],
                doc["rule_count"],
                len(checks),
                len(gaps),
                len(candidates),
                doc["catalogue_sha256"],
            ]
        )
        for key, text in gaps.items():
            open_rows.append([name, key, text])
        for c in candidates:

            def join(k):
                return "|".join(c[k])

            entries.append(
                [
                    name,
                    c["id"],
                    "|".join(s for s, obs in checks.items() if c["id"] in obs),
                    join("roles"),
                    join("missing_predictions"),
                    join("requires"),
                    join("assumes"),
                    join("conditions"),
                    join("overlap"),
                    join("sources"),
                ]
            )

    for item in scopes:
        scope = item["scope"]
        if scope.startswith("std.cosmology"):
            record(scope, run("discover", "--scope", scope))
    for key in ("des_lcdm", "pp_lcdm", "lens_lcdm", "missing"):
        record(key, run("discover", "points.plumb", "--theory", "history_" + key))
    write(
        out / "inventory.csv",
        "scope modules observations rules checks open candidates catalogue_sha256",
        counts,
    )
    write(
        out / "routes.csv",
        "scope observation checks roles missing_predictions requires assumes conditions overlaps sources",
        entries,
    )
    write(out / "open.csv", "scope key reason", open_rows)
    print(len(scopes), len(counts) - 4, len(set(r[1] for r in entries)), len(open_rows))


def main():
    a = options(extra)
    sample = [
        p
        for p in cases(Study(a), False)
        if p.tag in ("des_lcdm", "pp_lcdm", "lens_lcdm", "missing")
    ]
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        generate_files(root, sample)
        inventory(root, a.binary.resolve(), a.out)


if __name__ == "__main__":
    main()
