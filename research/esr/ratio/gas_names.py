"""Test the mapping between printed rows and the numeric release without reassigning the data."""

import re
from dataclasses import dataclass

import numpy as np

from gas_data import Gas, gas, label, pages, pressure
from gas_inputs import figure
from releases import options, write


@dataclass
class Match:
    data: Gas
    keys: dict
    published: dict
    assigned: dict

    def changed(self):
        return [k for k, n in self.assigned.items() if k != n]


def match(a):
    g = gas(a)
    rows = figure(a, "figure_data/table_z_fgas_M2500.dat").read_text().splitlines()
    if rows[0].split() != [
        "z",
        "fgas",
        "fgas.err",
        "M2500",
        "M2500.err",
        "Mgas",
        "Mgas.err",
        "Mtot",
        "Mtot.err",
    ]:
        raise ValueError("figure axes")
    x = {r[0]: np.array(r[1:], float) for r in (q.split() for q in rows[1:])}
    if len(rows) != 45 or set(x) != set(g.names):
        raise ValueError("different cluster list")
    assigned = {}
    print_rows = {}
    for row in figure(a, "tables/fgas_mass_table.tex").read_text().splitlines():
        parts = row.strip().rstrip("\\").split("&")
        k = label(parts[0].strip().replace("$-$", "-").replace("~", " "))
        (full,) = [v for v in g.names if v.startswith(k)]
        z, u, s, v, t, f, df, m, dm = map(float, parts[1:])
        if g.printed[full][1:] != [z, f, df, m, dm]:
            raise ValueError((full, "TeX and PDF disagree"))
        print_rows[full] = np.array([z, f, df, m, dm, u, s, v, t])
        valid = [
            key
            for key, p in x.items()
            if abs(p[0] - z) < 0.00051
            and abs(p[1] - f) < 0.000501
            and abs(p[3] - m) < 0.00501
        ]
        if len(valid) != 1:
            raise ValueError((full, "non-unique association", valid))
        assigned[full] = valid[0]
    if set(assigned.values()) != set(x) or any(assigned[assigned[k]] != k for k in x):
        raise ValueError("not an involution")
    return Match(g, x, print_rows, assigned)


def old(a):
    data = pages(a, "1402.6212v2", 9)
    pat = r"(?m)^((?:PKS|RX J|MACS J|Zwicky)[^\n]*)\n(\d+\.\d+)\n(\d+)\+\d+\n-\d+\n([\d.]+) ± ([\d.]+)\n([\d.]+) ± ([\d.]+)"
    return {label(k): list(map(float, r)) for k, *r in re.findall(pat, data)}


def profiles(a, key):
    path = figure(a, "figure_data/fgasDiff_profiles/" + key + ".dat")
    t, f, lo, hi = np.loadtxt(path).T
    if np.any(np.diff(t) >= 0) or not np.all((lo <= f) & (hi >= f)):
        raise ValueError(key)
    valid = t[-1] <= 2500 <= t[0]
    return [
        len(t),
        min(t),
        max(t),
        *(np.interp(2500, t[::-1], v[::-1]) if valid else "" for v in (f, lo, hi)),
    ]


def run(a):
    m = match(a)
    g = m.data
    p = pressure(a)
    info = old(a)
    f, x = g.apparent()
    rows, original, traces = [], [], []

    def midpoint(vector, index, unit):
        v = np.array([m.keys[k][index] for k in g.names])
        return ((v - unit) / vector).max() / 2 + ((v + unit) / vector).min() / 2

    factor = midpoint(f, 1, 0.00005)
    scale = midpoint(3 * x, 3, 0.0005)
    for i, k in enumerate(g.names):
        n = m.assigned[k]
        w = m.published[k]
        q = m.keys[k]
        raw = profiles(a, k)
        diff = max(
            abs(m.keys[n] - w)
            / np.array(
                [0.0005, 0.0005, 0.0005, 0.005, 0.005, 0.0005, 0.0005, 0.005, 0.005]
            )
        )
        rows.append(
            [
                k,
                n,
                int(n != k),
                g.z[i],
                *w[:5],
                *q[1:5],
                diff,
                factor,
                scale,
                factor * f[i] - q[1],
                scale * 3 * x[i] - q[3],
                int(k in p.names),
            ]
        )
        traces.append([k, *raw, q[1], w[1]])
        if k != n:
            original.append([k, n, *info[k], raw[3], q[1], w[1], q[3], w[3]])
    write(
        a.out / "gas_names.csv",
        "cluster same_numbers different exact_z printed_z printed_fraction printed_err printed_mass printed_merr release_fraction release_err release_mass release_merr max_round_units fraction_scale mass_scale delta_fraction delta_mass wan",
        rows,
    )
    write(
        a.out / "gas_profile.csv",
        "cluster bins delta_min delta_max f2500 low high figure printed",
        traces,
    )
    write(
        a.out / "gas_earlier.csv",
        "cluster other z_old radius_old mass_old merr_old f_old ferr_old profile figure_f printed_f figure_m printed_m",
        original,
    )


if __name__ == "__main__":
    run(options())
