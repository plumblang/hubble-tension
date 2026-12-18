"""Download or offline-verify the pinned inputs, including original checksum indexes."""

import csv
import hashlib
from pathlib import Path
from urllib.parse import quote

import fluxes
import heritage
import lenses
import multipoles
import transients
import unionsn
from releases import (
    CHECKSUM,
    DR1_BASE,
    END,
    EXP,
    HERE,
    PAPERS,
    PINS,
    PREFIX,
    PRIOR,
    RANGE_PIN,
    START,
    SUMS,
    SUPPLEMENT,
    ZIP,
    Library,
    fig4,
    need,
    options,
    search_inputs,
    write,
)

# isort: split
from surveys import OLD
from surveys import PINS as LIGHT

PHOTOMETRY = (
    *LIGHT,
    (
        OLD,
        "STAT+SYS.txt.gz",
        "20bc94a881893235a94fc5a1b1c995f4b35bfae333996c2a0ce2696cb05381f2",
    ),
)


def individual():
    with (HERE / "single_systematics.csv").open() as f:
        pins = list(csv.DictReader(f))
    if len(pins) != 24 or len({v["filename"] for v in pins}) != 24:
        raise ValueError("systematic release")
    for r in pins:
        name = r["filename"]
        if Path(name).name != name or not name.endswith(".npz"):
            raise ValueError("single file")
        entry = (LIGHT[3][0], "SingleSYS_CovMatrix/" + name, r["sha256"])
        if name in ("CALSPEC.npz", "CAL_SALT3.npz") and entry not in LIGHT:
            raise ValueError("calibration hash")
        yield entry


def manifest():
    yield from search_inputs()
    yield from PINS
    yield from (("https://arxiv.org/pdf/", k, pin) for k, pin in PAPERS.items())
    yield DR1_BASE, SUMS, CHECKSUM
    yield SUPPLEMENT
    for folder, digest in multipoles.FOLDERS.values():
        index = (
            "dr1_vac_dr1_full-shape-bao-clustering_v1.0_"
            + folder.replace("/", "_")
            + ".sha256sum"
        )
        yield multipoles.BASE + folder + "/", index, digest
    for k, digest in lenses.FILES.items():
        path = (
            "H0_inference_code/"
            if k.endswith((".py", ".ipynb"))
            else "h0licow_distance_chains/"
        )
        yield lenses.BASE, path + k, digest
    for path, digest, _ in unionsn.SETS.values():
        yield unionsn.BASE, path, digest
    yield fluxes.ROOT, "mch2gv79.py", fluxes.CODE
    yield fluxes.ROOT, "dat/indat/Union2020v16.dat", fluxes.CAT
    yield transients.FRB_REPO, transients.FRB_FILE, transients.FRB_PIN


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def local(args):
    Library(args.std)
    root = HERE.parents[2]
    paths = [EXP / "native" / "models.plumb", PRIOR / "age_matches.csv"]
    for name in [
        "des",
        "des_step",
        "des_late",
        "des_late_step",
        "des_omit_lya",
        "des_step_omit_lya",
    ]:
        paths.extend(PRIOR / folder / (name + ".csv") for folder in ["fits", "roots"])
    paths.extend(
        EXP / (k + ".py")
        for k in [
            "age_disks",
            "age_native",
            "age_shape",
            "archive",
            "audits",
            "bounds",
            "candles",
            "certificate",
            "clock_review",
            "companions",
            "disk_audit",
            "disk_refit",
            "dr16",
            "dr16_audit",
            "eboss",
            "exclusions",
            "external",
            "fitting",
            "forecasts",
            "growth",
            "growth_native",
            "histories",
            "monotone",
            "neighbours",
            "observations",
            "physics",
            "radial",
            "recovery",
            "render",
            "resolution",
            "search",
            "shape",
            "stacks",
            "surveys",
            "transfer",
            "validation",
        ]
    )
    paths.extend(EXP / "coverage" / (k + ".csv") for k in ("rates", "additions"))
    paths.extend([HERE.parent / "inputs.py", HERE.parent / "reproduce.py"])
    paths.extend(
        root / "scripts" / s
        for s in [
            "fetch_upstream.py",
            "native_reduction.py",
            "project_dovekie.py",
            "project_pantheon.py",
        ]
    )
    rows = [["std/lock.json", digest(args.std / "lock.json")]]
    rows.extend([str(p.relative_to(root)), digest(p)] for p in sorted(paths))
    with (HERE / "dependencies.csv").open() as f:
        expected = list(csv.reader(f))[1:]
    if rows != expected:
        raise ValueError(
            (
                "study dependencies changed",
                set(map(tuple, expected)) ^ set(map(tuple, rows)),
            )
        )


def run(args):
    local(args)
    heritage.acquire(args)
    sn = []
    for host, key, pin in dict.fromkeys((*PHOTOMETRY, *individual())):
        dest = need(args, host, key, pin)
        sn.append([dest.name, host + quote(key), pin])
    write(args.out / "candle_sources.csv", "file url sha256", sn)
    items = list(manifest())
    for host, path, pin in items:
        need(args, host, path, pin)
    for row in (args.cache / SUMS).read_text().splitlines():
        pin, path = row.split()
        if path.startswith(PREFIX):
            items.append((DR1_BASE, path, pin))
            need(args, DR1_BASE, path, pin)
    fig4(args)
    fluxes.lusso(args)
    items += multipoles.sources(args)
    rows = [[Path(k).name, url + quote(k), pin, "file"] for url, k, pin in items]
    rows.extend(
        [
            ["dr2_figure4.bin", ZIP, RANGE_PIN, f"bytes={START}-{END}"],
            ["lusso.tsv", fluxes.VIZIER, fluxes.PIN, "canonical fields 1-10"],
        ]
    )
    if len({r[0] for r in rows}) != len(rows):
        raise ValueError("colliding filenames")
    write(args.out / "sources.csv", "file url sha256 content", sorted(rows))
    print("checked", len(rows), "external inputs")


if __name__ == "__main__":
    run(options())
