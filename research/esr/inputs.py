"""Recover original ESR notebook outputs without executing the notebook."""

import csv
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.request

import numpy as np

HERE = Path(__file__).resolve().parent
PAPER = "4eaebe253b044a3f8358fcd20fa1c57db86a34f9"
DATA = "c35194c4859d7147324d3bf8ce5155a7a43e6ddd"
BASE = "https://raw.githubusercontent.com/DeaglanBartlett/ESR/"
DIST = "data/DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR/"
FILES = {
    "CC_Hubble.dat": (
        PAPER,
        "data/",
        "d1b604ef285ee22de6cad6b17b525c34dfaf92fcd74f734ab3574cc1a31d77d3",
    ),
    "Paper1_Plots.ipynb": (
        PAPER,
        "plotting/",
        "e79116ee83937a4616747b9a43d52f0c307c98c850fad229a09b8aff5a8d6663",
    ),
    "likelihood.py": (
        PAPER,
        "fitting/",
        "1bb6836bdc5d56a66a7d57c802e0e3b4a854721db13bbb4bf5c8deaae5f0277d",
    ),
    "Pantheon+SH0ES.dat": (
        DATA,
        DIST,
        "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    ),
    "Pantheon+SH0ES_STAT+SYS.cov": (
        DATA,
        DIST,
        "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    ),
}


def checked(path, sha):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"Unexpected bytes in {path}")
    return data


def fetch(cache, offline):
    cache.mkdir(parents=True, exist_ok=True)
    for name, (rev, folder, sha) in FILES.items():
        path = cache / name
        if not path.exists() and not offline:
            url = BASE + rev + "/esr/" + folder + name
            with urllib.request.urlopen(url, timeout=120) as src:
                raw = src.read()
            if hashlib.sha256(raw).hexdigest() != sha:
                raise ValueError(f"Unexpected bytes from {url}")
            path.write_bytes(raw)
        checked(path, sha)


def write(path, headings, rows):
    with path.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(headings.split())
        for row in rows:
            w.writerow([f"{x:.10g}" if isinstance(x, float) else x for x in row])


def recover(cache, out):
    cells = json.loads((cache / "Paper1_Plots.ipynb").read_bytes())["cells"]

    def output(i):
        return "".join(cells[i]["outputs"][0]["text"])

    rows, scores = [], {}
    for line in output(18).splitlines():
        if "output_" in line:
            dataset = "CC" if "output_cc_" in line else "SN"
        if re.match(r"^\|\s*\d+", line):
            fields = [x.strip() for x in line.strip("|").split("|")]
            rows.append([dataset, *fields])
    for line in output(16).splitlines():
        if "output_" in line:
            dataset = "CC" if "output_cc_" in line else "SN"
        if re.match(r"^\s*\d+ &", line):
            fields = line.strip().rstrip("\\").split(" & ")
            scores[dataset, int(fields[0])] = tuple(map(float, fields[-4:]))
    if len(rows) != 24 or len(scores) != 14:
        raise ValueError("Unexpected notebook layout")
    write(out / "shortlist.csv", "data rank expression reported_k total a0 a1 a2", rows)
    return scores


def load(cache, remap=False):
    cc = np.loadtxt(cache / "CC_Hubble.dat").T
    sn = np.genfromtxt(
        cache / "Pantheon+SH0ES.dat", names=True, dtype=None, encoding="utf8"
    )
    with (cache / "Pantheon+SH0ES_STAT+SYS.cov").open() as f:
        if int(next(f)) != len(sn):
            raise ValueError("Axis length")
        cov = np.loadtxt(f).reshape(len(sn), len(sn))
    mask = sn["zHD"] > 0.01
    ii = np.flatnonzero(mask)
    if remap:
        raw = checked(
            HERE.parent / "pantheon_axes/candidate-order.csv",
            "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8",
        )
        order = np.loadtxt(io.BytesIO(raw), delimiter=",", skiprows=1, dtype=int)
        if not np.array_equal(order[:, 0], np.arange(len(sn))) or not np.array_equal(
            np.sort(order[:, 1]), order[:, 0]
        ):
            raise ValueError("Not a permutation")
        ii = order[ii, 1]
    sn = sn[mask]
    if (
        cc.shape != (3, 32)
        or len(sn) != 1590
        or len(set(sn["CID"])) != 1473
        or sum(sn["IS_CALIBRATOR"]) != 10
    ):
        raise ValueError("Wrong selection")
    return cc, sn, cov[np.ix_(ii, ii)]


def tree_costs(cache, offline, out):
    import zipfile

    path = cache / "core.zip"
    if not path.exists() and not offline:
        urllib.request.urlretrieve(
            "https://zenodo.org/records/7339113/files/core_maths.zip?download=1", path
        )
    checked(path, "3fc95e977b7cd6684ffa2e162f9195bc8e77461874d0dbf161f41c8d4f56b31d")
    rows = []
    with zipfile.ZipFile(path) as z:
        for k in (5, 7, 9):

            def read(key):
                return z.open(f"core_maths/compl_{k}/{key}_{k}.txt")

            with (
                read("all_equations") as eq,
                read("trees") as trees,
                read("aifeyn") as costs,
            ):
                for i, (expr, tree, cost) in enumerate(
                    zip(eq, trees, costs, strict=True), 1
                ):
                    if (
                        i
                        not in {
                            5: {114, 192, 217, 232, 252, 257},
                            7: {3178, 4197, 4657},
                            9: {125299, 607990},
                        }[k]
                    ):
                        continue
                    tokens = re.findall("'([^']+)'", tree.decode())
                    n = len(
                        {"a" if token.startswith("a") else token for token in tokens}
                    )
                    code = len(tokens) * np.log(n)
                    if abs(code - float(cost)) > 1e-10:
                        raise ValueError("Tree cost mismatch")
                    rows.append(
                        (
                            k,
                            i,
                            expr.decode().strip(),
                            " ".join(tokens),
                            len(tokens),
                            n,
                            code,
                        )
                    )
    write(out / "trees.csv", "file_k line expression prefix nodes alphabet cost", rows)
    return {(k, e): code for k, _, e, _, _, _, code in rows}
