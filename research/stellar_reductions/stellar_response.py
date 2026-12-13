"""Audit which stellar calculations could transfer to the measured period and tip samples."""

import argparse
from math import log10
from pathlib import Path
import re

from astropy.io import fits
import numpy as np

from cepheids import SOURCES as CEPHEIDS, release_rows
from inputs import ARXIV, CANDIDATE, HOSTS, PAIRS, evidence, page, prepare, read_json, require, unique, verify
from ladder import C, L, Y, SOURCES as LADDER, gls
from model_figures import cepheids, tip
from recheck import extract, screened

MODELS = {
    "1907.03775v3.pdf": (ARXIV+"1907.03775v3", "597b21143d104c5d763996ecc42e9b28cbd1ece0ba8aeffef93a6b7ebfbe0add"),
    "1907.03778v4.pdf": (ARXIV+"1907.03778v4", "38a0387390c9a476bb13adc73792f2144c2e58464d70fe8e97cc8c5f04937c02"),
    "2512.14814v1.pdf": (ARXIV+"2512.14814v1", "738ef989e44dc838784b53c64b1eb895993d8b124ffd87943c5d393dda64efaa"),
    "1604.05691v1.pdf": (ARXIV+"1604.05691v1", "8ef8d28221ae453b8417da4be14c2363e10e558f99f39c5baffaa28a4b2820ce"),
}


def coefficients(raw):
    def pairs(file, n):
        pattern = r"^\s*(\d{1,2})\s+(\d\.\d{2})\s+(\d\.\d{2})(?:\s|$)"
        return unique((int(m[1]), tuple(map(float, m.groups()[1:]))) for s in
                      page(raw/file, n).splitlines() if (m := re.match(pattern, s)))

    full = pairs("1907.03775v3.pdf", 8)
    short = pairs("1907.03778v4.pdf", 5)
    layout = page(raw/"2512.14814v1.pdf", 5)
    aligned = np.array([s.split()[2:] for s in layout.splitlines()
                        if s.strip().startswith(("2nd crossing", "3rd crossing"))], float)
    require(list(full) == list(range(5, 14)) and short == {k: full[k] for k in range(7, 14)}
            and np.array_equal(aligned, np.array(list(full.values())).T), "response table disagreement")
    approx = page(raw/"1907.03778v4.pdf", 10)
    require("3.85" in approx and "simple average" in approx, "D19 averaging prescription")
    proxy = page(raw/"2512.14814v1.pdf", 6)
    require("0.7705 + 0.2754" in proxy, "period to mass proxy")
    print(f"B mean over 14 entries {np.mean(list(short.values())):.8f}, "
          f"over 18 entries {aligned.mean():.8f}, range [{aligned.min()}, {aligned.max()}]")
    return full


def mass_proxy(period):
    return 10**(.7705+.2754*np.log10(period/10.))


def tracks(raw):
    rows = []
    for pg, z in enumerate((.014, .006, .002), 25):
        body = page(raw/"1604.05691v1.pdf", pg)
        require(f"Table A.{pg-24}." in body and "fundamental mode" in body, "Anderson model page")
        rotation = None
        for line in body.splitlines():
            if "ωini" in line:
                rotation = float(line.split()[-1])
            t = line.split()
            if not t or t[0].rstrip("∗") not in {"2", "3"}:
                continue
            require(len(t) == 17 and rotation in (0., .5, .9), "Anderson table columns")
            m, p, current, q = map(float, [t[1], t[3], t[4], t[12]])
            rows.append(dict(table=pg-24, Z=z, rotation=rotation, crossing=int(t[0][0]),
                             turnback=int("∗" in t[0]), initial=m, entering=current, P_enter=p, P_exit=q,
                             proxy_enter=f"{mass_proxy(p):.5f}", proxy_exit=f"{mass_proxy(q):.5f}"))
    require(len(rows) == 53 and sum(r["turnback"] for r in rows) == 10, "missing model tracks")
    data = [r for r in rows if not r["turnback"]]
    periods = np.array([r[k] for r in data for k in ("P_enter", "P_exit")])
    current = np.repeat([r["entering"] for r in data], 2)
    slope, intercept = np.polyfit(np.log10(periods/10), np.log10(current), 1)
    error = mass_proxy(periods)/current-1.
    print(f"Both boundaries, full crossings, unweighted OLS: {intercept:.6f} + {slope:.6f} p, "
          f"proxy/entry mass - 1 in [{min(error):.4f}, {max(error):.4f}]")
    return rows, periods.max(), current.max()


def grid(mass, table):
    """Two endpoint values per crossing. No extrapolation across mass."""
    knots = np.array(sorted(table))
    require(np.all((knots[0] <= mass) & (mass <= knots[-1])), "mass outside model grid")
    values = np.array([table[k] for k in knots])
    lo = np.searchsorted(knots, mass, side="right")-1
    hi = np.searchsorted(knots, mass)
    bracket = values[np.column_stack((lo, hi))]
    linear = np.stack([np.interp(mass, knots, y) for y in values.T], axis=1)
    return linear, bracket.min((1, 2)), bracket.max((1, 2))


def response(x, b):
    require(0 <= x <= .15, "outside the stated Cepheid simulation interval")
    return 2.5*(1.3/2+b)*log10(1+x)


def limits(op, lower, upper):
    require(np.all(lower <= upper), "inverted range")
    pos, neg = np.maximum(op, 0), np.minimum(op, 0)
    return pos@lower+neg@upper, pos@upper+neg@lower


def projection(raw, table, x, max_period, max_mass, out):
    groups, _, order, _ = release_rows(raw)
    stars = [s for h in HOSTS for s in groups[h]]
    ids = np.array([s.index for s in stars])
    y, design, cov = [fits.getdata(raw/f).astype(float) for f in (Y, L, C)]
    design = design.T
    _, fit, _, _, _ = gls(y, design, cov, np.r_[0:3130, 3209:3214])
    host_columns = [order.index(h) for h in HOSTS]
    op = (fit[host_columns]-fit[37])[:, ids]
    membership = np.stack([np.array([s.host == h for s in stars]) for h in HOSTS])
    np.testing.assert_allclose(op@membership.T, np.eye(len(HOSTS)), atol=1e-11, rtol=0)
    rows, _ = extract(raw)
    weights = np.array([1/(float(r["a"])**2+float(r["b"])**2) for r in rows])
    op = np.vstack([op, np.average(op, axis=0, weights=weights)])
    periods = 10.**(1.+design[ids, 41])
    printed = np.array([s.period for s in stars])
    require(np.all(abs(periods-printed) <= .5*10**(np.floor(np.log10(periods))-3)), "period precision")
    mass = mass_proxy(periods)
    linear, lower, upper = grid(mass, table)
    a, b = limits(op, response(x, lower), response(x, upper))
    all_b = np.array(list(table.values()))
    c, d = limits(op, response(x, np.full(len(mass), all_b.min())), response(x, np.full(len(mass), all_b.max())))
    fixed = response(x, 3.85)
    np.testing.assert_allclose(op@np.full(len(stars), fixed), fixed, atol=1e-11, rtol=0)
    both = op@response(x, linear)
    shifted = mass_proxy(periods*np.sqrt(1+x))
    alternate = op@response(x, grid(shifted, table)[0].mean(1))
    result = []
    for i, h in enumerate((*HOSTS, "paired_mean")):
        subset = membership[i] if h in HOSTS else np.ones(len(stars), bool)
        result.append(dict(host=h, count=subset.sum(), M_min=f"{min(mass[subset]):.5f}",
                           M_max=f"{max(mass[subset]):.5f}", below7=(mass[subset] < 7).sum(),
                           P_above_A16=(periods[subset] > max_period).sum(),
                           M_above_A16=(mass[subset] > max_mass).sum(),
                           neg_weight=f"{-op[i, op[i] < 0].sum():.6f}", candidate=f"{fixed:.7f}",
                           linear_second=f"{both[i,0]:.7f}", linear_third=f"{both[i,1]:.7f}",
                           linear_equal=f"{both[i].mean():.7f}", linear_adjust_P=f"{alternate[i]:.7f}",
                           local_lo=f"{a[i]:.7f}", local_hi=f"{b[i]:.7f}",
                           global_lo=f"{c[i]:.7f}", global_hi=f"{d[i]:.7f}"))
    print(f"{len(stars)} rows, {sum(mass < 7)} below 7 solar masses. "
          f"Paired mean ΔC under adjacent hull [{a[-1]:.7f}, {b[-1]:.7f}] mag")
    if out:
        evidence("stellar_loadings.csv", [dict(equation0=s.index, host=s.host, id=s.name,
                 period=f"{periods[i]:.9f}", mass=f"{mass[i]:.7f}", B_lo=lower[i], B_hi=upper[i],
                 **{h: f"{v:.10f}" for h, v in zip((*HOSTS, "paired_mean"), op[:, i], strict=True)})
                 for i, s in enumerate(stars)], out)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    raw = args.raw
    prepare(raw, {**MODELS, **PAIRS, **{n: CEPHEIDS[n] for n in
                  ("table2.tex", "optical_wes_R22_for19fromR16.dat", "R22_orig19_NIR.out")},
                  **{n: LADDER[n] for n in (C, L, Y)}}, args.fetch)
    verify(CANDIDATE/"candidate.plumb", "5c9058a9ad9c65a7c0b3d763331749b64ed7d869bb1af0d8fdc925617cde5f58")
    verify(CANDIDATE/"witness.json", "2b31f6a238bd79b291f4fc8c6668f6ffe283dd2967476b6f699501b89690148a")
    x = float(read_json(CANDIDATE/"witness.json")["x"])
    require(response(0., 3.85) == screened(0.) == 0., "GR limit")
    table = coefficients(raw)
    model = raw/"1907.03775v3.pdf"
    points, comparison = cepheids(model, table)
    rgb = tip(model, x)
    tracks_a, pmax, mmax = tracks(raw)
    diagnostic = projection(raw, table, x, pmax, mmax, args.out)
    for name, result in (("cepheid_models", points), ("stellar_slopes", comparison), ("tip_models", rgb),
                         ("mass_proxy", tracks_a), ("stellar_projection", diagnostic)):
        evidence(name+".csv", result, args.out)


if __name__ == "__main__":
    main()
