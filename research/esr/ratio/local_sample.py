"""Auditable low-redshift selections. No distance residual cut."""

import csv
import re
from dataclasses import dataclass

import numpy as np
from scipy.spatial import cKDTree

from local_inputs import HOST, TABLES
from releases import need, options, write

# isort: split
from observations import SOURCES, C, check_hoyt_rows, load_table
from surveys import PINS, metadata


def sky(ra, dec):
    a, d = np.deg2rad([ra, dec])
    return np.stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)], axis=-1)


# ICRS to Galactic axes. The solar velocity is from Carr et al. (2112.01471).
ROTATE = np.array(
    [
        [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
        [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
        [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669],
    ]
)
DIPOLE = sky(264.021, 48.253) @ ROTATE


def cmb(hel, directions):
    beta = directions @ DIPOLE * (369.82 / C)
    return (1 + hel) * np.sqrt((1 + beta) / (1 - beta)) - 1


def identity(name):
    return re.sub(r"^sn(?=[12][0-9]{3})", "", name.strip().lower())


def column(rows, key, t=float):
    return np.array([r[key] if t != float or r[key] else np.nan for r in rows], dtype=t)


def marks(names, ra, dec, z, t0, pp, des):
    ids = {identity(r["CID"]) for r in pp}
    obs = {identity(r["CID"]) for r in des}
    sk = sky(column(pp, "RA"), column(pp, "DEC"))
    if any(abs(column(pp, "DEC")) > 90):
        raise ValueError("invalid coordinates")
    angles, near = cKDTree(sk).query(sky(ra, dec))
    times = column(des, "PKMJD")
    he = column(des, "zHEL")
    for i, labels in enumerate(names):
        hits = []
        if ids.intersection(labels):
            hits.append("pp_name")
        if angles[i] <= 2 * np.sin(np.deg2rad(30 / 3600) / 2):
            hits.append("pp_sky_" + pp[near[i]]["CID"])
        if obs.intersection(labels):
            hits.append("des_name")
        if np.any((abs(times - t0[i]) < 10) & (abs(he - z[i]) < 0.003)):
            hits.append("des_epoch")
        yield "|".join(hits)


@dataclass
class Local:
    ztf: list
    pp: list
    flags: np.ndarray
    excludes: np.ndarray
    global_host: list
    local: list

    def cut(self, low=0.01, high=0.06, extended=False):
        rows = self.ztf
        sources = ("z_gal", "z_nonSEDm", "z_SEDm") if extended else ("z_gal",)
        hel = column(rows, "redshift")
        return (
            (self.flags == "")
            & (column(rows, "x0") > 0)
            & (hel > low)
            & (hel < high)
            & np.isin(column(rows, "source", str), sources)
            & (column(rows, "sn_type", str) == "snia-cosmo")
            & (column(rows, "lccoverage_flag", str) == "1.0")
            & (column(rows, "fitquality_flag", str) == "1.0")
        )

    def kept(self, low=0.01, high=0.06, ladder=False):
        z = column(self.pp, "zHD")
        keep = (z > low) & (z < high) & (self.excludes == "")
        if not ladder:
            ids = column(self.pp, "CID", str)
            keep &= ~np.isin(ids, ids[column(self.pp, "USED_IN_SH0ES_HF", int) == 1])
        return keep


def load(args):
    for row in [*SOURCES, PINS[2]]:
        need(args, *row)
    pp, hoyt = [load_table(args.cache / SOURCES[i][1]) for i in (0, 2)]
    check_hoyt_rows(pp, hoyt)
    des = list(metadata(args.cache / "DES-Dovekie_Metadata.csv").values())

    def get(k):
        path = "tables__" + k + "_data.csv"
        with need(args, HOST, path, TABLES[path]).open() as f:
            rows = list(csv.DictReader(f))
        ids = column(rows, "ztfname", str)
        if len(rows) != 3628 or len(set(ids)) != len(ids):
            raise ValueError(path)
        return rows

    ztf = get("snia")

    def hosts(k):
        tab = {r["ztfname"]: r for r in get(k)}
        return [tab[row["ztfname"]] for row in ztf]

    names = [
        {identity(r[k]) for k in ("ztfname", "iau_name")} - {"", "none", "nan"}
        for r in ztf
    ]
    flags = list(
        marks(
            names, *(column(ztf, k) for k in ("ra", "dec", "redshift", "t0")), pp, des
        )
    )
    cal = {identity(r["CID"]) for r in pp if int(r["IS_CALIBRATOR"])}
    des_id = {identity(r["CID"]) for r in des}
    times, red = column(des, "PKMJD"), column(des, "zHEL")
    epoch = {
        identity(r["CID"])
        for r in pp
        if np.any(
            (abs(times - float(r["PKMJD"])) < 10)
            & (abs(red - float(r["zHEL"])) < 0.003)
        )
    }
    excludes = []
    for r in pp:
        name = identity(r["CID"])
        excludes.append(
            "|".join(
                k
                for k, v in [
                    ("des_name", des_id),
                    ("calibrator", cal),
                    ("des_epoch", epoch),
                ]
                if name in v
            )
        )
    return Local(
        ztf,
        pp,
        np.array(flags),
        np.array(excludes),
        hosts("globalhost"),
        hosts("localhost"),
    )


def run(a):
    obs = load(a)
    rows = []
    ztf, pp = obs.ztf, obs.pp
    for name, tab, kind, bad, keep, alt in [
        ("ztf", ztf, "ztfname", obs.flags, obs.cut(), obs.cut(extended=True)),
        ("pp", pp, "CID", obs.excludes, obs.kept(), obs.kept(high=0.15, ladder=True)),
    ]:
        skypos = sky(
            column(tab, "ra" if name == "ztf" else "RA"),
            column(tab, "dec" if name == "ztf" else "DEC"),
        )
        z = column(tab, "redshift" if name == "ztf" else "zHEL")
        cz = cmb(z, skypos)
        for i, r in enumerate(tab):
            rows.append(
                [
                    name,
                    i,
                    r[kind],
                    r.get("source", r.get("IDSURVEY")),
                    z[i],
                    cz[i],
                    cz[i] - float(r["zCMB"]) if name == "pp" else "",
                    bad[i],
                    int(not r.get("x0")) if name == "ztf" else 0,
                    int(keep[i]),
                    int(alt[i]),
                ]
            )
        print(name, len(tab), sum(bad != ""), sum(keep), sum(alt))
    write(
        a.out / "local_members.csv",
        "catalogue row object source hel cmb difference possible_overlap missing_flux primary expanded",
        rows,
    )


if __name__ == "__main__":
    run(options())
