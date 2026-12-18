"""Re-reduce two Dn4000 bands from the released JWST fluxes. No FLRW age prior."""

import argparse
import csv
from dataclasses import dataclass
import hashlib
import io
from pathlib import Path
import tarfile
import urllib.request

from astropy.io import fits
import numpy as np
from scipy.optimize import linear_sum_assignment

RELEASE = "https://zenodo.org/api/records/19354838/files/"
SSP = "https://raw.githubusercontent.com/micappe/ppxf_data/ee81d141a350a852833948a68af9ca194cde2e8e/"
TARS = {
    "Archive": "a86d7b2eca99a1a4df9035952b908e5640ee29ca2c6b03dde3e285036f91f514",
    "DeepDive": "34473b5b6edcd14994475b4b94d2d8512563b31110db46b6c4fc78fb52959272",
}
SPS = {
    "galaxev": "b267e087a74ffa8fd08833ad44d1e28f588c9e6a4a0d32aa9e29975c464d70a7",
    "emiles": "6a1b1a70db4d95f67afe0adbe254f111eb2b50412b9f311714c54ffba18c6f0e",
    "fsps": "ba91a316c75a1725831edbc3700725abe9e4f51111a55d3860253844be8d7ff5",
}


def arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True, parents=True)
    args.out.mkdir(exist_ok=True, parents=True)
    return args


def obtain(args, name, url, digest):
    path = args.cache / name
    if not path.is_file() and not args.offline:
        with urllib.request.urlopen(url, timeout=240) as response:
            raw = response.read()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f"hash mismatch at {url}")
        path.write_bytes(raw)
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"hash mismatch at {path}")
    return path


def save(path, header, rows):
    with path.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow(
                [f"{x:.10g}" if isinstance(x, (float, np.floating)) else x for x in row]
            )


def window(z):
    if 1.7 <= z < 1.9:
        return "low"
    if 2.1 <= z < 2.3:
        return "high"
    return "out"


@dataclass
class Galaxy:
    key: str
    z: float
    mass: float
    av: float
    uvj: int
    ssfr: int
    program: str
    published: float
    wave: np.ndarray
    flux: np.ndarray
    sigma: np.ndarray
    resolution: np.ndarray
    valid: np.ndarray

    @property
    def joint(self):
        return self.uvj == 1 and self.ssfr == 1


def bands(g):
    # Pixel centres as in the index convention. A masked centre cannot be imputed.
    w = g.wave
    edge = 0.5 * (w[1:] + w[:-1])
    left = np.r_[2 * w[0] - edge[0], edge]
    right = np.r_[edge, 2 * w[-1] - edge[-1]]
    observations = []
    counts = []
    for lo, hi in ((3850, 3950), (4000, 4100)):
        centre = (lo <= w) & (w < hi)
        keep = centre & g.valid
        counts += [keep.sum(), centre.sum()]
        if keep.sum() < 30 or not np.all(keep == centre):
            continue
        if w[keep][0] > lo + 3 or w[keep][-1] < hi - 3 or np.diff(w[keep]).max() > 3:
            continue

        # Common factors in F_nu = lambda_obs^2 F_lambda/c cancel. Uniform-centre
        # and fractional-bin integrations are separate reductions of the same data.
        def mean(m, weight):
            factor = (w[m] / 4000) ** 2 * weight / np.sum(weight)
            return g.flux[m] @ factor, np.linalg.norm(g.sigma[m] * factor)

        overlap = np.maximum(0, np.minimum(right, hi) - np.maximum(left, lo))
        cover = (overlap > 0) & g.valid
        if abs(overlap[cover].sum() - (hi - lo)) > 1e-8:
            continue
        observations.append(
            (*mean(keep, np.ones(keep.sum())), mean(cover, overlap[cover])[0])
        )
    if len(observations) != 2:
        return counts, None
    (b, eb, bf), (r, er, rf) = observations
    if min(b, r, bf, rf) <= 0:
        raise ValueError(g.key)
    return counts, (r / b, np.hypot(er / b, r * eb / b**2), rf / bf)


def galaxies(args):
    for tag, digest in TARS.items():
        stem = f"{tag}_SEPphot"
        path = obtain(args, tag + ".tar.gz", RELEASE + stem + ".tar.gz/content", digest)
        with tarfile.open(path, "r:gz") as t:
            files_in_archive = [
                (n.name, t.extractfile(n).read())
                for n in t
                if n.isfile()
                and "/._" not in n.name
                and n.name.endswith((".fits", ".csv"))
            ]
            names = [name for name, _ in files_in_archive]
            blobs = dict(files_in_archive)
            if len(names) != len(set(names)):
                raise ValueError("duplicate archive paths")

            def read_file(key):
                return blobs[f"{stem}/{key}"]

            def table(key):
                with fits.open(io.BytesIO(read_file(key)), memmap=False) as f:
                    return f[1].data.copy()

            meta = table(f"{tag}_QG.fits")
            files = list(
                csv.DictReader(io.StringIO(read_file(f"{tag}_QG_master.csv").decode()))
            )
            by_id = {int(r["id"]): r for r in files}
            if len(meta) != len(files) or len(meta) != len(by_id):
                raise ValueError("incomplete master")
            for row in meta:
                ident = int(row["id"])
                key = ("DJA-" if tag == "Archive" else "DD-") + str(ident)
                z = float(row["z"])
                if abs(z - float(by_id[ident]["z"])) > 1e-6:
                    raise ValueError(key)
                if window(z) == "out":
                    yield None, (key, z, "out")
                    continue
                (fname,) = [
                    n for n in names if "/data/" in n and n.endswith(f"-{ident}.fits")
                ]
                spec = table(fname.split("/", 1)[1])
                w = spec["wavelength"].astype(float) * 1e4 / (1 + z)
                f = spec["flambda"].astype(float) * 1e19
                e = spec["flambda_err"].astype(float) * 1e19
                r = spec["R"].astype(float)
                v = (
                    (spec["valid_mask"] == 1)
                    & (e > 0)
                    & np.isfinite(f + e + r)
                    & (r > 0)
                )
                if not np.all(np.diff(w) > 0):
                    raise ValueError(key)
                pid = "|".join(
                    sorted(
                        {
                            s.split("_")[-2]
                            for k, s in by_id[ident].items()
                            if k.startswith("file") and s.endswith(".fits")
                        }
                    )
                )
                g = Galaxy(
                    key,
                    z,
                    np.log10(row["stellar_mass_bg"]),
                    float(row["Av_bg"]),
                    int(row["UVJQG_ez"]),
                    int(row["sSFRQG_bg"]),
                    pid,
                    float(row["Dn4000"]),
                    w,
                    f,
                    e,
                    r,
                    v,
                )
                yield g, (key, z, window(z))


def groups(sample):
    for name, keep in (
        ("clean", lambda x: True),
        ("joint", lambda x: x.joint),
        ("massive", lambda x: x.joint and x.mass >= 11),
        ("above_6e10", lambda x: x.joint and x.mass >= np.log10(6e10)),
    ):
        yield (
            name,
            tuple(
                [g for g in sample if window(g.z) == side and keep(g)]
                for side in ["low", "high"]
            ),
        )
    low, high = [
        [g for g in sample if g.joint and window(g.z) == side]
        for side in ["low", "high"]
    ]
    for name in ["mass", "mass_av", "program_mass"]:
        cost = np.full((len(low), len(high)), 1e6)
        for i, a in enumerate(low):
            for j, b in enumerate(high):
                dm = abs(a.mass - b.mass)
                da = abs(a.av - b.av)
                if dm > 0.10 or (name == "mass_av" and da > 0.3):
                    continue
                if name == "program_mass" and not set(
                    a.program.split("|")
                ).intersection(b.program.split("|")):
                    continue
                cost[i, j] = dm / 0.10 + (da / 0.3 if name == "mass_av" else 0)
        pairs = [
            (low[i], high[j])
            for i, j in zip(*linear_sum_assignment(cost), strict=True)
            if cost[i, j] < 1e6
        ]
        yield name, ([p[0] for p in pairs], [p[1] for p in pairs])


def reduce_archive(args):
    selection, log, sample = [], [], []
    for g, row in galaxies(args):
        selection.append(row)
        if g is None:
            continue
        counts, obs = bands(g)
        log.append(
            [
                g.key,
                g.program,
                g.z,
                g.uvj,
                g.ssfr,
                g.mass,
                g.av,
                *counts,
                g.published,
                *([*obs, "used"] if obs else ["", "", "", "coverage"]),
            ]
        )
        if obs is not None:
            sample.append(g)
    if len({s[0] for s in selection}) != len(selection):
        raise ValueError("duplicate galaxy")
    save(args.out / "windows.csv", "object z window", selection)
    save(
        args.out / "breaks.csv",
        "object pid z UVJ sSFR logM Av B_valid B_total R_valid R_total catalogue mean_Fnu pixel_SE edge_weighted status",
        log,
    )
    return sample


if __name__ == "__main__":
    args = arguments()
    sample = reduce_archive(args)
    for key, (a, b) in groups(sample):
        print(
            key,
            len(a),
            len(b),
            [(x.key, y.key) for x, y in zip(a, b)] if "mass" in key else "",
        )
