"""Construct alternative, overlapping evidence panels. Hash raw data before use."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import io
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cholesky, solve_triangular, block_diag, cho_solve, cho_factor

HERE = Path(__file__).resolve().parent
HUBBLE = HERE.parents[2]
sys.path[:0] = [str(HUBBLE / "scripts"), str(HERE.parent)]
from project_pantheon import SOURCES, load_cov, load_table, check_hoyt_rows  # noqa: E402
from project_dovekie import DOVEKIE_BASE, DOVEKIE_FILES, load_dovekie  # noqa: E402
from fetch_upstream import fetch  # noqa: E402
from inputs import write, FILES, BASE  # noqa: E402

C = 299792.458
K = 648000 / np.pi * 149597870700 / 1e6 / 31557600
STD_SHA = "24204d4e9d17e39ac924bb3a424870a46651a9617283088f66d5efd5ea558bea"


def options(extra=None):
    p = argparse.ArgumentParser()
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--std", type=Path, default=HUBBLE.parent / "plumb" / "std")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--offline", action="store_true")
    if extra:
        extra(p)
    args = p.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    args.cache.mkdir(exist_ok=True, parents=True)
    return args


def unique(pairs):
    data = dict(pairs)
    if len(pairs) != len(data):
        raise ValueError("duplicate JSON field")
    return data


def pinned(path, pin):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != pin:
        raise ValueError(f"unexpected bytes in {path}")
    return data


class Library:
    def __init__(self, root):
        self.root = root
        self.lock = json.loads(
            pinned(root / "lock.json", STD_SHA), object_pairs_hook=unique
        )

    def data(self, key):
        key = "data/" + key
        data = pinned(self.root / key, self.lock["artifacts"][key]["sha256"])
        if key.endswith(".csv"):
            return np.loadtxt(io.BytesIO(data), delimiter=",")
        return json.loads(data, object_pairs_hook=unique)

    def module(self, name):
        meta = self.lock["modules"][name]
        return pinned(self.root / meta["path"], meta["sha256"]).decode()

    def block(self, key):
        stems = {
            **{
                name: (".axes.json", ".table.json", ".cov.json")
                for name in (
                    "eboss_lrg_dr16",
                    "eboss_dr16_qso_bao_rsd",
                    "boss_dr12_bao_rsd",
                    "desi_dr1_fs_lrg2",
                )
            },
            "cc_moresco15": ("_axes.json", "_means.json", "_cov.json"),
            "desi_dr2_bao": (".axes.json", ".table.json", ".cov.json"),
            "dovekie_split": ("_axes.json", "_means.json", "_cov.csv"),
            "pantheon_disjoint": ("_axes.json", "_means.json", "_cov.csv"),
        }
        axes, table, cov = (self.data(key + end) for end in stems[key])
        axes = axes["items"]
        labels = [a["id"] for a in axes]
        if labels != [r["label"] for r in table["rows"]]:
            raise ValueError("axis mismatch")
        if isinstance(cov, dict):
            if labels != cov["labels"]:
                raise ValueError("covariance axis mismatch")
            cov = np.array(
                [[float(Fraction(v)) for v in row] for row in cov["entries"]]
            )
        z = np.array([float(a["coordinate"].split("=")[1]) for a in axes])
        y = np.array([float(Fraction(r["values"]["value"])) for r in table["rows"]])
        roles = np.array([a["role"] for a in axes])
        return Block(z, y, cov, roles)


@dataclass
class Block:
    z: np.ndarray
    y: np.ndarray
    cov: np.ndarray
    role: np.ndarray

    def __post_init__(self):
        if len(
            set(map(len, [self.z, self.y, self.cov, self.role]))
        ) > 1 or not np.allclose(self.cov, self.cov.T, rtol=0, atol=1e-12):
            raise ValueError("inconsistent axes")
        self.W = solve_triangular(
            cholesky(self.cov, lower=True), np.eye(len(self.z)), lower=True
        )

    def subset(self, use):
        return Block(
            self.z[use], self.y[use], self.cov[np.ix_(use, use)], self.role[use]
        )

    def with_block(self, other):
        return Block(
            np.r_[self.z, other.z],
            np.r_[self.y, other.y],
            block_diag(self.cov, other.cov),
            np.concatenate([self.role, other.role]),
        )


@dataclass
class Supernovae:
    z: np.ndarray
    hel: np.ndarray
    y: np.ndarray
    W: np.ndarray
    cid: np.ndarray
    survey: np.ndarray
    cal: np.ndarray
    step: np.ndarray

    def __post_init__(self):
        if self.W.shape != (len(self.z), len(self.z)) or not np.isfinite(self.y).all():
            raise ValueError("SN axes")

    def subset(self, mask):
        # Marginal of a dense precision, never a principal precision submatrix.
        precision = self.W.T @ self.W
        p = precision[np.ix_(mask, ~mask)]
        weight = precision[np.ix_(mask, mask)] - p @ cho_solve(
            cho_factor(precision[np.ix_(~mask, ~mask)]), p.T
        )
        return Supernovae(
            self.z[mask],
            self.hel[mask],
            self.y[mask],
            cholesky(weight),
            self.cid[mask],
            self.survey[mask],
            self.cal[mask],
            self.step[mask],
        )


def search_inputs():
    name = "CC_Hubble.dat"
    rev, folder, pin = FILES[name]
    return [
        *SOURCES,
        *[(DOVEKIE_BASE, f, s) for f, s in DOVEKIE_FILES],
        (BASE + rev + "/esr/" + folder, name, pin),
    ]


def get_data(args):
    for url, f, digest in search_inputs():
        if args.offline and not (args.cache / f).is_file():
            raise FileNotFoundError(args.cache / f)
        fetch(args.cache, url, f, digest)
    return Library(args.std)


def read_sn(cache):
    ds, z, hel, y, _, precision = load_dovekie(cache)
    ids = np.array(
        [
            r.split()[1]
            for r in (cache / "DES-Dovekie_HD.csv").read_text().splitlines()
            if r.strip().startswith("SN:")
        ]
    )
    if len(ids) != 1820 or sum(ds != 10) != 197:
        raise ValueError("unexpected DES selection")
    des = Supernovae(
        z, hel, y, cholesky(precision), ids, ds, np.zeros(len(z), bool), ds != 10
    )
    table, hoyt = [load_table(cache / SOURCES[i][1]) for i in (0, 2)]
    check_hoyt_rows(table, hoyt)
    cov, _ = load_cov(cache / SOURCES[1][1])

    def column(key, dtype=float, rows=table):
        return np.array([r[key] for r in rows], dtype=dtype)

    z = column("zHD")
    hel = column("zHEL")
    cid = column("CID", str)
    survey = column("IDSURVEY", int)
    cal = column("IS_CALIBRATOR", int) == 1
    flagged = np.unique(cid[cal | (column("USED_IN_SH0ES_HF", int) == 1)])
    keep = (z > 0.01) & ~np.isin(cid, flagged)
    if (sum(keep), len(np.unique(cid[keep])), sum(cal), len(flagged)) != (
        1298,
        1228,
        77,
        281,
    ):
        raise ValueError("unexpected Pantheon selection")

    def pp(mask, rows):
        weight = solve_triangular(
            cholesky(cov[np.ix_(mask, mask)], lower=True), np.eye(sum(mask)), lower=True
        )
        values = column("m_b_corr", rows=rows) - cal * column("CEPH_DIST")
        return Supernovae(
            z[mask],
            hel[mask],
            values[mask],
            weight,
            cid[mask],
            survey[mask],
            cal[mask],
            survey[mask] == 57,
        )

    return {
        "des": des,
        "pp": pp(keep, table),
        "hoyt": pp(keep, hoyt),
        "ladder": pp(keep | cal, table),
    }


def clocks(lib, cache):
    cc = lib.block("cc_moresco15")
    original = np.loadtxt(cache / "CC_Hubble.dat")
    # Same measurements, including the 0.445 review vs 0.4497 release coordinates.
    old = np.array(
        [
            0.179,
            0.199,
            0.352,
            0.38,
            0.4004,
            0.425,
            0.445,
            0.4783,
            0.593,
            0.68,
            0.781,
            0.875,
            1.037,
            1.363,
            1.965,
        ]
    )
    replaced = np.isin(original[:, 0], old)
    z, y, e = original[~replaced].T
    if not np.array_equal(original[replaced, 0], old) or not np.array_equal(
        original[replaced, 1],
        [75, 75, 83, 83, 77, 87.1, 92.8, 80.9, 104, 92, 105, 125, 154, 160, 186.5],
    ):
        raise ValueError("clock correspondence changed")
    other = Block(z, y, np.diag(e**2), np.repeat("cc.remaining", len(z)))
    return cc, other


def overlap(out, data):
    des = data["des"]
    rows = []
    for name in ["pp", "ladder"]:
        pp = data[name]
        for k, pid in enumerate(pp.cid):
            for j in np.where(des.cid == pid)[0]:
                rows.append(
                    [
                        name,
                        pid,
                        int(pp.cal[k]),
                        pp.survey[k],
                        des.survey[j],
                        pp.z[k],
                        des.z[j],
                        pp.hel[k],
                        des.hel[j],
                    ]
                )
    write(
        out / "overlap.csv",
        "selection literal_CID calibrator survey_pp survey_des zHD_pp zHD_des zHEL_pp zHEL_des",
        rows,
    )
    return rows


if __name__ == "__main__":
    a = options()
    lib = get_data(a)
    sn = read_sn(a.cache)
    print([(k, len(v.y), sum(v.step)) for k, v in sn.items()])
    common = overlap(a.out, sn)
    print("literal overlap", len({r[1] for r in common if r[0] == "pp"}))
    print("chronometers", [len(block.z) for block in clocks(lib, a.cache)])
    print(lib.block("desi_dr2_bao").y)
