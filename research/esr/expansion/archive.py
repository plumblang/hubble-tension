"""Materialize and offline-replay representative audits, proofs and negative controls."""

from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from audits import (
    cases,
    check_point,
    call,
    generate_files,
    lens_distances,
    HEADER,
    extra,
    Point,
    compare_bins,
)
from observations import options, write, unique
from physics import canonical
from render import render, SOURCE
from search import Study, PANELS


def runs(study):
    points = list(cases(study, False))
    sample = next(p for p in points if p.tag == "des_b4_05_12345")
    fit, _ = canonical(study.panel(PANELS["des"]), sample.result, 0.30, 32)
    tag = "restricted"
    text = render(tag, fit, sample.scope)
    shape = compare_bins(study.lib.block("dovekie_split"), fit)
    points.append(
        Point(
            tag,
            tag,
            fit,
            sample.scope,
            dict(sn=shape, clocks=fit.clocks, geometry=fit.bao),
            text,
        )
    )
    lenses = []
    for p in points:
        if p.group == "lens":
            for label, d, chi in lens_distances(p.result):
                lenses.append([p.tag, label, d, chi])
    write(study.args.out / "lenses.csv", "tag lens Ddt_Mpc chi2", lenses)
    return points


def additional(study):
    import numpy as np
    from histories import menu
    from monotone import panel_for, loaded

    sn = study.lib.block("dovekie_split")

    def make(key, fit, shift):
        expected = dict(sn=compare_bins(sn, fit), clocks=fit.clocks, geometry=fit.bao)
        return Point(
            key,
            "extra",
            fit,
            "des_geometry",
            expected,
            render(key, fit, "des_geometry", shift),
        )

    for name in ("des", "des_step"):
        panel = panel_for(study, name)
        shift = name == "des_step"
        for fit in loaded(study.args.out, panel, name):
            if fit.model.label in ("p2_1", "p1_34", "p1_457", "p1_123456789"):
                yield make(name + "_" + fit.model.label, fit, shift)
        for table in ("convex", "imitation"):
            with (study.args.out / (table + ".csv")).open() as src:
                for row in csv.DictReader(src):
                    if row["panel"] != name:
                        continue
                    if table == "convex":
                        key = "convex_" + str(round(100 * float(row["omega"])))
                        model = menu()["b4_05_12345"]
                        h = float(row["h"])
                    else:
                        model = menu()[row["model"]]
                        key = "imitate_" + str(model.n)
                        h = float(row["H0"])
                    params = np.array(
                        [h] + [float(row["q" + str(i)]) for i in range(1, model.n + 1)]
                    )
                    yield make(name + "_" + key, panel.result(model, params), shift)


def compare(source, root, archive):
    for filename in source.iterdir():
        if not archive:
            if filename.read_bytes() != (root / filename.name).read_bytes():
                raise ValueError(f"different generated source {filename.name}")
        else:
            shutil.copyfile(filename, root / filename.name)


def archive(a):
    binary = a.binary.resolve()
    root = a.scratch.resolve()
    create = not a.replay
    if create and root.exists() and any(root.iterdir()):
        raise ValueError("use an empty destination for new receipts")
    root.mkdir(parents=True, exist_ok=True)
    import companions
    import growth_native

    study = Study(a)
    points = runs(study)
    points.extend(additional(study))
    proofs = ["direction", "physics", "limits", "relations"]
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        generate_files(work, points)
        shutil.copyfile(a.out / "physics.plumb", work / "physics.plumb")
        shutil.copyfile(SOURCE / "direction.plumb", work / "direction.plumb")
        shutil.copyfile(SOURCE / "limits.plumb", work / "limits.plumb")
        shutil.copyfile(SOURCE / "relations.plumb", work / "relations.plumb")
        (work / "companions.plumb").write_text(companions.content(study, points))
        (work / "growth.plumb").write_text(growth_native.content(a.out))
        compare(work, root, create)
    if create:
        call(root, binary, "lock", ".")
    call(root, binary, "lock", "--check", ".")
    proofrows = []
    for name in proofs:
        receipt = root / "receipts" / name / "receipt.json"
        if create:
            call(
                root,
                binary,
                "check",
                name + ".plumb",
                "--locked",
                "--offline",
                "--out",
                receipt.parent,
            )
        call(root, binary, "replay", receipt, "--target", name + ".plumb", "--offline")
        doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
        for key, finding in doc["body"]["findings"].items():
            disposition = finding["disposition"]
            if disposition.get("outcome", {}).get("outcome") != "conditional_result":
                raise ValueError((name, key, disposition))
            proofrows.append([name, key, doc["envelope"]["body_sha256"]])
    write(a.out / "proofs.csv", "case claim body_sha256", proofrows)
    for module in ("companions", "growth"):
        receipt = root / "receipts" / module / "receipt.json"
        if create:
            call(
                root,
                binary,
                "check",
                module + ".plumb",
                "--locked",
                "--offline",
                "--out",
                receipt.parent,
            )
        call(
            root, binary, "replay", receipt, "--target", module + ".plumb", "--offline"
        )
        if module == "companions":
            companions.summarize(study, points, receipt)
        else:
            growth_native.summarize(a.out, receipt)
    with ThreadPoolExecutor(max_workers=a.jobs) as workers:
        rows = list(workers.map(lambda p: check_point(root, binary, p, create), points))
    if not create:
        with (a.out / "audits.csv").open() as f:
            if {r["tag"]: r["body_sha256"] for r in csv.DictReader(f)} != {
                r[0]: r[-1] for r in rows
            }:
                raise ValueError("audit hashes changed")
    write(a.out / "audits.csv", HEADER, rows)
    print(
        "audits",
        len(rows),
        "proofs",
        len(proofrows),
        "compiler",
        hashlib.sha256(binary.read_bytes()).hexdigest(),
    )


def arguments(p):
    extra(p)
    p.add_argument("--replay", action="store_true")


if __name__ == "__main__":
    a = options(arguments)
    if not a.scratch:
        raise ValueError("supply --scratch for a fresh archive or its replay")
    if not a.replay:
        archive(a)
    else:
        # Recomputed summaries must agree, never overwrite the originals.
        original = a.out
        with tempfile.TemporaryDirectory() as folder:
            a.out = Path(folder)
            for name in (
                "fits",
                "roots",
                "imitation.csv",
                "convex.csv",
                "audits.csv",
                "flows.csv",
                "bounded.csv",
                "growth.csv",
                "growth_checks.csv",
            ):
                src = original / name
                if src.is_dir():
                    shutil.copytree(src, a.out / name)
                else:
                    shutil.copyfile(src, a.out / name)
            shutil.copyfile(a.scratch / "physics.plumb", a.out / "physics.plumb")
            archive(a)
            for name in (
                "overlap",
                "audits",
                "proofs",
                "lenses",
                "companions",
                "balanced",
                "growth_native",
            ):
                filename = name + ".csv"
                if (a.out / filename).read_bytes() != (
                    original / filename
                ).read_bytes():
                    raise ValueError(f"recomputed {filename} changed")
