"""Recover three public cluster reductions and match objects before any comparison."""

import re
from dataclasses import dataclass

import numpy as np
import pymupdf

from gas_inputs import document, release
from releases import options, write

G = 5.340e43
MP = 8.4089e-58
MPC = 3.0857e24
PIVOT = 3.0e14
RHO = (
    3.0e6 * 3.0857e22 / (8 * np.pi * 6.67430e-11 * 1.9891e30)
)  # Msun/Mpc^3 per (km/s/Mpc)^2
HE = 6.64465620 / 1.67262158
N = 0.24 / (0.76 * HE)
NE = 1 + 2 * N
NTOT = 1 + (1 + N) / NE
MU = (1 + HE * N) / (NE * NTOT)


def pages(a, k, *numbers):
    with pymupdf.open(document(a, k), filetype="pdf") as pdf:
        return "\n".join(pdf[i - 1].get_text() for i in numbers).replace("−", "-")


def label(name):
    s = name.replace("∗", "").strip().lower()
    if s.startswith("abell "):
        return "a" + str(int(s.split()[-1].removesuffix("a")))
    return {
        "pks 0745-191": "pks0745",
        "iras 09104+4109": "i09104",
        "cl j1415.2+3612": "cl1415+3612",
        "macs j1423.8+2504": "macs1423.8+2404",
        "macs j1423+2404": "macs1423.8+2404",
        "ms 1054-0321": "ms1054.5-0321",
        "rx j2129.7+0005": "rxj2129.6+0005",
    }.get(
        s,
        s.replace("zwicky", "z")
        .replace("macs j", "macs")
        .replace("spt j", "spt")
        .replace("rcs j", "rcs")
        .replace(" ", ""),
    )


@dataclass
class Gas:
    names: list
    z: np.ndarray
    pixel: np.ndarray
    fraction: np.ndarray
    err: np.ndarray
    mass: np.ndarray
    merr: np.ndarray
    cor: np.ndarray
    distance: np.ndarray
    reference: np.ndarray
    printed: dict

    def conversion(self, D):
        p = self.pixel * D
        tot = G * MP * MU / p
        gas = (1 + self.z) / (
            2.0e7
            * np.sqrt(MPC**5 * np.pi * NE * p**3)
            * NTOT
            * MU
            * MP
            * D
            * (1 + self.z) ** 2
        )
        return tot, gas / tot

    def apparent(self):
        tot, C = self.conversion(self.distance)
        return self.fraction / C, self.mass / tot / PIVOT


def gas(a):
    t = pages(a, "2111.09343v1", 5)
    lines = ["Perseus", *t.split("Perseus\n", 1)[1].splitlines()[:263]]
    data = release(a, "data/fgas.dat").read_text().splitlines()
    if data[0].strip() != "44":
        raise ValueError("unexpected gas sample size")
    names = [x.split()[0] for x in data[1:] if x.strip()]
    q = np.loadtxt(release(a, "data/fgas.dat"), skiprows=1, usecols=range(1, 12))
    if (len(set(names)), q.shape) != (44, (44, 11)) or not (
        np.all(q[:, :8] > 0)
        and np.all(abs(q[:, 8]) < 1)
        and np.all(q[:, 9:] > 0)
        and np.all(q[:, 2:4] == [0.8, 1.2])
    ):
        raise ValueError("angular release")
    cat = {}
    for i in range(0, len(lines), 6):
        name, z, _, _, f, m = lines[i : i + 6]
        keys = [k for k in names if k.startswith(label(name))]
        if len(keys) != 1 or keys[0] in cat:
            raise ValueError((name, keys))
        key = keys[0]
        if abs(float(z) - q[names.index(key), 0]) > 0.00051:
            raise ValueError((name, z, q[names.index(key), 0]))
        cat[key] = [name, float(z), *map(float, (f + " ± " + m).split(" ± "))]
    return Gas(names, *q[:, [0, 1, 4, 5, 6, 7, 8, 9, 10]].T, cat)


@dataclass
class Pressure:
    names: list
    z: np.ndarray
    measurement: np.ndarray
    err: np.ndarray
    nu: np.ndarray
    c: np.ndarray
    loc: np.ndarray
    scale: np.ndarray
    alpha: np.ndarray
    distance: np.ndarray


def pressure(a):
    t = pages(a, "2101.09389v1", 6)
    entries = ["Abell 2029", *t.split("Abell 2029\n", 1)[1].splitlines()[:139]]
    names, values = [], []
    for i in range(0, len(entries), 10):
        name, z, r, *params, dlo = entries[i : i + 10]
        names.append(label(name))
        dist = params.pop().split("+")[0]
        if float(dlo) >= 0 or len(params) != 5:
            raise ValueError(name)
        values.append([z, *r.split(" ± "), *params, dist])
    x = np.array(values, float)
    if (
        x.shape != (14, 9)
        or len(set(names)) != 14
        or np.min(x[:, [0, 1, 2, 3, 6, 7, 8]]) <= 0
    ):
        raise ValueError("pressure axes")
    return Pressure(names, *x.T)


@dataclass
class Distance:
    names: list
    z: np.ndarray
    values: dict
    raw: dict


def distances(a):
    def read(j):
        t = pages(a, "astro-ph/0512349v2", j, j + 1)
        pieces = re.split(r"(?m)^((?:Abell|CL|MS|MACS|RX|ZW) [J0-9][^\n]*)\n", t)
        if len(pieces) != 2 * 38 + 1:
            raise ValueError((j, len(pieces)))
        return list(zip(pieces[1::2], pieces[2::2], strict=True))

    cat = read(29)
    names = [label(k) for k, _ in cat]
    z = np.array([float(data.splitlines()[0]) for k, data in cat])
    if len(set(names)) != 38:
        raise ValueError("duplicate")
    raw = {"data": [k for k, _ in cat]}
    values = {}
    for j, model in [(31, "hydro"), (34, "cut"), (36, "isothermal")]:
        obs = []
        raw[model] = []
        for key, (name, t) in zip(names, read(j), strict=True):
            if key != label(name):
                raise ValueError((key, name))
            raw[model].append(name)
            matches = re.findall(r"(?m)^(\d+\.\d+)\+(\d+\.\d+)\n-(\d+\.\d+)$", t)
            if not matches:
                raise ValueError(name)
            mid, hi, lo = matches[-1]
            obs.append([mid, lo, hi])
        values[model] = np.array(obs, float) * 1000
    check_columns(a, z, values)
    return Distance(names, z, values, raw)


def check_columns(a, z, values):
    # The text stream does not encode which uncertain quantity is D_A.
    # Read only the z and D_A columns by physical position on rotated pages.
    with pymupdf.open(document(a, "astro-ph/0512349v2"), filetype="pdf") as pdf:

        def column(page, y):
            return [
                w[4].replace("−", "-")
                for w in sorted(pdf[page - 1].get_text("words"))
                if abs(w[1] - y) < 1.0
            ]

        redshift = [
            float(x)
            for page in (29, 30)
            for x in column(page, 596.5)
            if re.fullmatch(r"\d\.\d+", x)
        ]
        if not np.array_equal(redshift, z):
            raise ValueError("redshift column")
        for key, page, y, v in [
            ("hydro", 31, 188, 236.5),
            ("cut", 34, 164.5, 172.5),
            ("isothermal", 36, 164.5, 172.5),
        ]:
            seq = column(page, y) + column(page + 1, v)
            seq = [x for x in seq if re.fullmatch(r"(?:\d+\.\d+\+|-)\d+\.\d+", x)]
            if len(seq) != 76:
                raise ValueError((page, seq))
            rows = []
            for center, lower in zip(seq[::2], seq[1::2], strict=True):
                m, u = map(float, center.split("+"))
                rows.append([m, -float(lower), u])
            if not np.array_equal(np.array(rows) * 1000, values[key]):
                raise ValueError((page, "distance column"))


def run(a):
    g, p, d = gas(a), pressure(a), distances(a)
    F, M = g.apparent()
    rows = []
    for i, k in enumerate(g.names):
        rows.append(
            [
                k,
                *g.printed[k],
                g.z[i],
                F[i],
                g.err[i] * F[i],
                M[i] * 3,
                M[i] * 3 * g.merr[i],
                g.cor[i],
                g.distance[i],
                np.sqrt(g.reference[i] / (G * MP * MU * RHO)),
                F[i] - g.printed[k][2],
            ]
        )
    write(
        a.out / "gas_fraction.csv",
        "key name table_z fraction err M14 Merr14 z converted error mass14 mass_error14 correlation DA_ref H_ref delta",
        rows,
    )
    rows = []
    for i, k in enumerate(p.names):
        z = p.z[i]
        rows.append(
            [
                k,
                z,
                p.measurement[i],
                p.err[i],
                p.nu[i],
                p.c[i],
                p.loc[i],
                p.scale[i],
                p.alpha[i],
                p.distance[i],
            ]
        )
    write(a.out / "gas_pressure.csv", "key z R sd df nc loc scale alpha DA", rows)
    rows = []
    for i, k in enumerate(d.names):
        rows.append(
            [
                k,
                d.z[i],
                *[v[i] for v in d.raw.values()],
                *np.concatenate([v[i] for v in d.values.values()]),
            ]
        )
    write(
        a.out / "gas_distance.csv",
        "key z data hydro_label cut_label iso_label hydro lower upper cut cut_lower cut_upper iso iso_lower iso_upper",
        rows,
    )
    rows = []
    for k in sorted(set(g.names + p.names + d.names)):
        redshifts = [u.z[u.names.index(k)] if k in u.names else "" for u in (g, p, d)]
        z = [v for v in redshifts if v != ""]
        rows.append([k, *redshifts, len(z), max(z) - min(z)])
    write(a.out / "gas_overlap.csv", "key gas pressure distance n spread", rows)


if __name__ == "__main__":
    run(options())
