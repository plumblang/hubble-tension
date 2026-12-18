"""Read locked Plumb observations, public likelihoods and the prior finite menu."""

from __future__ import annotations

import csv
import hashlib
import re
import struct
import sys
import time
import zlib
from dataclasses import dataclass
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

import h5py
import numpy as np
import pymupdf
from scipy.linalg import block_diag

HERE = Path(__file__).resolve().parent
EXP = HERE.parent / "expansion"
sys.path.insert(0, str(EXP))
import observations
from dr16 import PINS, extractions
from histories import menu
from monotone import forms
from observations import (
    Block,
    Library,
    clocks,
    fetch,
    pinned,
    search_inputs,
)

options = observations.options
write = observations.write
PRIOR = EXP / "results"
MODELS = menu() | forms()
FOCUS = (
    "lcdm",
    "p1_148",
    "p2_17",
    "cpl",
    "p1_34",
    "b4_05_12345",
    "b5_12_123456789abc",
    "stretch",
    "constant",
)
TARGET = (0.7, 1.5)
LOW, HIGH = 0.706, 1.484
DH, DM, DV, HDM = (
    "bao.d_h_over_r_d",
    "bao.d_m_over_r_d",
    "bao.d_v_over_r_d",
    "bao.d_h_over_d_m",
)
AP = "ap.d_m_over_d_h"

PAPERS = {
    "2611.09856v1": "a224bb61abf7a838b5a5ae78e838efea7cee98fa5faa1ea0d9433c80a488b7ed",
    "2601.08103v1": "7390894e95da33148e2d55a340cecd529a8cfe2105be6eff863ce4d0b5a10254",
    "2507.18946v1": "58576f91aa3b528bf72b4f80d56ab3840364047e7ebe93c92e81f928983197dd",
    "2511.16850v1": "bb69065ef3cc23baafbe24bafaf81c60e8edfb4b3dbfb5a0e17e4d25eae9276e",
    "2606.25214v1": "46ae13f2900514aff94c15cb3537291001a89e3707cc6dfd6768339a279a62b1",
    "2105.12692v3": "f1135b32b2688c4084410ba13d7326b8053096ebaeaa41bbdfad08957ebedc07",
    "2404.03000v1": "40f6651b000fef3948f717eca1327f4481b0f0ebf6b067b467ea46296de10290",
    "2008.08586v1": "629e022c0d00cf96594600c68c45a84a580f14a09cf6722981cb45f90a328cde",
    "2105.04025v1": "cec4269db60928d0c38413df338b3681924b82e6e3e06ab82efeb0a69f163bf2",
    "2607.14254v2": "5367fe22e33472a8f292ab03ade97ad42cdd407d7d3bae70368b8962b8eebc9e",
    "2612.07714v1": "6080ea610ab577859844fd1fc23cd2eec70bdf7145235f08d317cd97fcb83b39",
    "1710.00844v1": "0fcdf1d82dc4300b60193865a1e4da18ed7153b8953e13f089c92898c121d3d6",
    "1907.04869v2": "879f65dc8d29b1dd11b46ed7f15f8fbffb498d4d8695826876a64396660f4623",
    "2601.19424v2": "aaf37239e92bc109542ce80dd942554f5a8b33d83f92f17884abedd5d9777e16",
    "1204.3674v2": "b0ef013dbb4f671d977e22fc2c67070f61c75debb1feef4fec5854435f1538bb",
    "1909.07742v3": "8a56c9d821139a4d5ed065b63e158b03c5106ec42c672622e4bcad5853388663",
    "1801.03043v3": "70c66341685690af8a8ab4bfee511b69a4d6db849b3b06ba87d74dc852b50d49",
    "2205.06258v2": "bb11312616380cdaaec2d7090ab1b025685332bc297cef85e26cba863acb2c53",
    "2610.10215v1": "f189bfe1c3ee3e819afa807934f09aa8b552d841a73d9535ff1f8e0756ab3e18",
    "2608.27830v2": "6e91474674392a638f4d1fc3fd2ab90dcc550cf322c6f08469dced40b0d1eb3c",
    "2503.14742v3": "ba50867fa4d23415702fd967081f78832744d3590b692f713ec2b9570eaa5496",
    "2411.12021v5": "ab76aa1638b3a6cf5acdd2004dd06f40594764207e99617472043756c7388067",
    "2503.14738v3": "1e82f26e4cc3901b16168cd147f252bfa804f9c3caad3f4f7e3532640d237841",
    "2607.27410v3": "6fcc44addcd8843a46fc6016753955a5f16c7a3b2593c5c8e74250dc1c632674",
    "2607.19619v3": "148dab1621e1ff262d3afa823589e640e0c6ca6eada866493a386203cd060ee9",
    "2601.14864v2": "7992e6fb0929853715690ebfab24ead67458de1881394fb866ddcbf6d5d48688",
    "2106.11317v2": "7821bd95dfadb412211baa398ee984b5c8604596ac732301e4ecf4b7a9b7b9cf",
}
SUPPLEMENT = (
    "https://zenodo.org/records/22135162/files/",
    "dr2-unified-tracer-data.zip",
    "2f7491331b704f4cd58b76a3e7ad08de4030eca078736a825cf054836292304a",
)
DR1_BASE = "https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/v1.0/data/likelihood/"
SUMS = "dr1_vac_dr1_full-shape-bao-clustering_v1.0_data_likelihood.sha256sum"
CHECKSUM = "3e1a5f17dcf068eb535c25f5c6c56a028a86e79e5804e4069dcb14d424034065"
PREFIX = "likelihood_shapefit_spectrum-poles-rotated+bao-recon_syst-rotation-hod-photo_"
ZIP = "https://zenodo.org/records/16644577/files/dr2-bao-zenodo.zip?download=1"
START, END = 1301935414, 1301983999
RANGE_PIN = "4bf8d5dc1fe99d2d1aa3515cfaef4a829d34bdd4363e3b2d058374c71911f372"
NAMES = ("BGS", "LRG1", "LRG2", "LRG3", "ELG2", "QSO")
Z = np.array([0.295, 0.510, 0.706, 0.919, 1.317, 1.491])
FID = np.array([3.1180, 1.6858, 1.1399, 0.8162, 0.5029, 0.4228])


def need(args, host, path, digest):
    dest = args.cache / Path(path).name
    if args.offline and not dest.exists():
        raise FileNotFoundError(dest)
    for trial in range(3):
        try:
            fetch(args.cache, host, path, digest)
            return dest
        except (URLError, TimeoutError):
            if trial == 2:
                raise
            time.sleep(2**trial)


def paper(args, key, pages):
    path = need(args, "https://arxiv.org/pdf/", key, PAPERS[key])
    with pymupdf.open(path, filetype="pdf") as doc:
        return "\n".join(doc[p - 1].get_text() for p in pages).replace("−", "-")


def require(text, numbers):
    tokens = re.findall(r"-?\d+(?:\.\d+)?", text)
    for v in numbers:
        if str(v) not in tokens:
            raise ValueError(("paper token missing", v))


def fig4(args):
    """Only fetch the ZIP range containing Fig. 4, excluding 1.27 GB of chains."""
    path = args.cache / "dr2_figure4.bin"
    if not args.offline and not path.exists():
        req = Request(ZIP, headers={"Range": f"bytes={START}-{END}"})
        with urlopen(req, timeout=120) as src:
            if src.headers["Content-Range"] != f"bytes {START}-{END}/1306284840":
                raise ValueError("expected just the published ZIP segment")
            raw = src.read(END - START + 2)
            if hashlib.sha256(raw).hexdigest() != RANGE_PIN:
                raise ValueError("DR2 archive changed")
            path.write_bytes(raw)
    raw = pinned(path, RANGE_PIN)
    blocks = {}
    for part in raw.split(b"PK\x03\x04")[1:]:
        n, k = struct.unpack_from("<HH", part, 22)
        name = part[26 : 26 + n].decode()
        if name.startswith("dr2-bao-zenodo/figure4/") and name.endswith(
            ("_raw.txt", "_corrected.txt")
        ):
            stream = zlib.decompressobj(-15)
            data = stream.decompress(part[26 + n + k :], 50000)
            if not stream.eof or Path(name).name in blocks:
                raise ValueError("DR2 ZIP incomplete or duplicate")
            file = name.split("/")[-1]
            z, y = np.loadtxt(data.splitlines()).T
            if not np.all(np.diff(z) > 0) or np.min(y) < 0 or not np.isfinite(y).all():
                raise ValueError(file)
            blocks[file] = z, y
    if len(blocks) != 8:
        raise ValueError("expected four raw and four corrected distributions")
    return blocks


def join(*blocks):
    return Block(
        np.concatenate([b.z for b in blocks]),
        np.concatenate([b.y for b in blocks]),
        block_diag(*(b.cov for b in blocks)),
        np.concatenate([b.role for b in blocks]),
    )


def one(z, y, s, role):
    return Block(np.array([z]), np.array([y]), np.array([[s * s]]), np.array([role]))


def two(z, y, u, sy, su, rho, roles=(DM, DH)):
    cov = np.array([[sy * sy, rho * sy * su], [rho * sy * su, su * su]])
    return Block(np.array([z, z]), np.array([y, u]), cov, np.array(roles))


def pick(block, *fields):
    idx = [
        np.flatnonzero((block.z == z) & (block.role == role)).item()
        for z, role in fields
    ]
    if len(set(idx)) != len(idx):
        raise ValueError("duplicate coordinate")
    return block.subset(np.array(idx))


def shapefit(args, lib):
    """Appendix A. Marginalize growth and tilt by selecting covariance rows."""
    txt = paper(args, "2411.12021v5", range(62, 66))
    if re.findall(r"\(A\.(\d+)\)", txt) != [str(j) for j in range(1, 25)]:
        raise ValueError("ShapeFit equations")
    data = np.array(re.findall(r"-?\d+\.\d{6}", txt), float).reshape(2, 6, 14)
    require(paper(args, "2411.12021v5", [70]), [f"{v:.4f}" for v in FID])
    panels = {}
    for label, rows in zip(("dr1_fs", "dr1_fs_bao"), data, strict=True):
        parts = []
        for z, row in zip(Z, rows, strict=True):
            cov = np.zeros((4, 4))
            cov[np.triu_indices(4)] = row[4:] * 1e-4
            cov += np.triu(cov, 1).T
            np.linalg.cholesky(cov)
            parts.append(
                Block(np.array([z, z]), row[:2], cov[:2, :2], np.array([DV, HDM]))
            )
            if z == 0.706 and label == "dr1_fs":
                check = lib.block("desi_dr1_fs_lrg2")
                if not (
                    list(check.role[:2]) == [DV, HDM]
                    and np.all(check.z == z)
                    and np.allclose(row[:4], check.y, atol=1e-12, rtol=0)
                    and np.allclose(cov, check.cov, atol=1e-12, rtol=0)
                ):
                    raise ValueError("ShapeFit and Plumb disagree")
        panels[label] = join(*parts)
    return panels


def vac(args):
    """Separate DESI DR1 VAC likelihood in qiso,qap coordinates."""
    sums = need(args, DR1_BASE, SUMS, CHECKSUM).read_text()
    parts = []
    for line in sums.splitlines():
        digest, file = line.split()
        if not file.startswith(PREFIX):
            continue
        path = need(args, DR1_BASE, file, digest)
        with h5py.File(path, "r") as data:
            t = data["observable/shapefit"]
            if list(t["labels_values"][:]) != [
                b"qiso",
                b"qap",
                b"df",
                b"dm",
            ] or not np.array_equal(data["window/value"][:], np.eye(4)):
                raise ValueError("unexpected ShapeFit coordinates")
            z = t.attrs["zeff"]
            j = np.flatnonzero(abs(Z - z) < 0.000501).item()
            scale = np.array([t["qiso"].attrs["DV_over_rd_fid"], FID[j]])
            y = scale * np.array([t[n + "/value"][:].item() for n in ("qiso", "qap")])
            c = data["covariance/value"][:2, :2] * np.outer(scale, scale)
            parts.append(Block(np.repeat(z, 2), y, c, np.array([DV, HDM])))
    parts.sort(key=lambda x: x.z[0])
    if not np.allclose([b.z[0] for b in parts], Z, atol=0.000501, rtol=0):
        raise ValueError("missing or duplicated ShapeFit tracer")
    return join(*parts)


def forest(args):
    text = paper(args, "2607.27410v3", [19])
    require(
        text,
        [
            "4.578",
            "0.052",
            "4.572",
            "0.046",
            "39.32",
            "0.33",
            "8.600",
            "0.066",
            "0.225",
        ],
    )
    split = paper(args, "2607.19619v3", [20])
    require(
        split,
        [
            "2.13",
            "37.21",
            "0.82",
            "9.40",
            "0.20",
            "-0.469",
            "2.40",
            "40.64",
            "0.99",
            "8.28",
            "0.17",
            "-0.467",
            "2.81",
        ],
    )
    return {
        "smooth": one(2.33, 4.578, 0.052, AP),
        "combined": one(2.33, 4.572, 0.046, AP),
        "full": two(2.33, 39.32, 8.600, 0.33, 0.066, 0.225),
        "split": join(
            two(2.13, 37.21, 9.40, 0.82, 0.20, -0.469),
            two(2.40, 40.64, 8.28, 0.99, 0.17, -0.467),
        ),
    }


def angular(args):
    require(paper(args, "2601.14864v2", [13]), ["0.851", "19.74", "0.60"])
    require(paper(args, "2601.14864v2", range(1, 7)), ["19.51", "0.41"])
    return {
        "des_mask": one(0.851, 19.74, 0.60, DM),
        "des_full": one(0.851, 19.51, 0.41, DM),
    }


@dataclass
class Point:
    model: object
    theta: np.ndarray
    amp: float
    chi: float
    step: float

    def values(self, z):
        return self.model.evaluate(z, self.theta)

    def ratio(self, z=TARGET):
        low, high = self.values(z)[0]
        return high / low


def prior(name):
    points = {}
    for folder, tag, amp in [("fits", "p", "amplitudes"), ("roots", "b", "amp")]:
        with (PRIOR / folder / (name + ".csv")).open() as stream:
            for row in csv.DictReader(stream):
                k = row["model"]
                t = np.array(
                    [row["h"], *[row[f"{tag}{i}"] for i in range(1, int(row["k"]))]],
                    float,
                )
                m = MODELS[k]
                if (
                    k in points
                    or len(t) != len(m.box()[0])
                    or not np.all(np.isfinite(t))
                ):
                    raise ValueError((name, k))
                points[k] = Point(
                    m,
                    t,
                    float(row[amp] or "nan"),
                    float(row["chi2"]),
                    float(row["step"]),
                )
    if set(points) != set(MODELS):
        raise ValueError(name)
    return points


def basis(args):
    for spec in (search_inputs()[-1], *PINS):
        need(args, *spec)
    lib = Library(args.std)
    dr2 = lib.block("desi_dr2_bao")
    require(
        paper(args, "2503.14738v3", [14]),
        ["0.706", "19.455", "0.330", "1.484", "12.817", "0.516"],
    )
    pair = pick(dr2, (HIGH, DH), (LOW, DH))
    if not np.allclose(pair.y, [12.817, 19.455], atol=0.0005, rtol=0):
        raise ValueError("DR2 released central values versus Table IV")
    cc, old = clocks(lib, args.cache)
    sets = shapefit(args, lib)
    sets["dr1_vac"] = vac(args)
    eb = {d.name: d for d in extractions(lib, args.cache)}
    return dr2, cc, old, sets, eb


def unified(args):
    """Table IX and Fig. 6. QSO1 is common to both alternative binnings."""
    txt = paper(args, "2608.27830v2", [14])
    data = txt.split("rM,H\nLEQ\n")[1].split("TABLE IX")[0]
    rows = np.array(re.findall(r"-?\d+\.\d{3}", data), float).reshape(7, 11)
    if not np.array_equal(rows[:, 0], [0.950, 1.329, 1.828, 0.903, 1.095, 1.299, 1.49]):
        raise ValueError("Table IX")
    parts = []
    for z, v, _, ap, _, _, dm, sm, dh, sh, rho in rows:
        if abs(dm / dh - ap) > 0.003 or abs(np.cbrt(z * dm**2 * dh) - v) > 0.05:
            raise ValueError("inconsistent unified-tracer axes")
        parts.append(two(z, dm, dh, sm, sh, rho))
    return {"unified": join(*parts[:3]), "narrow": join(*parts[3:], parts[2])}
