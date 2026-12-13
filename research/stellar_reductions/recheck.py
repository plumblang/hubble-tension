"""Recover the ten N4258-relative stellar contrasts from the two papers and H0DN."""

import argparse
import re
from collections import defaultdict
from decimal import Decimal as D
from math import log10, sqrt
from pathlib import Path

import numpy as np

import cepheids
import colour_fit
import edges
import ladder
import optical
import selection
import tips

from inputs import (ANCHOR, CANDIDATE, HOSTS, NETWORK, PAIRS, STUDY, check_reference, evidence,
                    page, prepare, read_json, require, unique, verify)


def paper_events(raw):
    a1 = page(raw / "R24.pdf", 23)
    anchor = re.search(r"N4258\s+(\d+\.\d+)\s+(\d+\.\d+)a", a1)
    require(anchor and "Table A1." in a1, "R24 A1 anchor")
    a1 = a1.split("CCHP JWST Selected Targets, N = 11")[1].split("Mean")[0]
    c = []
    for line in a1.strip().splitlines():
        host, mu, sigma, sn, *_ = line.split()
        c.append((host.removesuffix("b"), sn, D(mu), D(sigma), not host.endswith("b")))

    f25 = raw / "F25.pdf"
    table = page(f25, 25).split("Table 2. JWST Galaxy Distance Moduli")[1]
    t = []
    for line in table.split("Here we compare")[0].strip().splitlines()[1:]:
        sn, host, mu, sigma, jagb, jerr, _, _ = line.split()
        require((jagb == "...") == (jerr == "..."), f"JAGB mask {host}")
        t.append((host, sn, D(mu), D(sigma), jagb != "..."))

    geom = re.search(r"geometric distance modulus of (\d+\.\d+) ± (\d+\.\d+)", page(f25, 21))
    tip = re.search(r"NGC 4258:\s+(\d+\.\d+) mag for the TRGB", page(f25, 24))
    require(geom and tip, "F25 NGC 4258 reference and zero point")
    return c, t, tuple(map(D, (*anchor.groups(), *geom.groups(), tip[1])))


def host_rows(events):
    by_host = defaultdict(list)
    for n, (h, sn, *values) in enumerate(events, 1):
        by_host[h].append((n, sn, *values))
    require(by_host.keys() == HOSTS.keys(), "wrong host set")
    result = {}
    for h, expected in HOSTS.items():
        group = by_host[h]
        require(tuple(row[1] for row in group) == expected, f"missing or repeated SN in {h}")
        require(all(row[2:] == group[0][2:] for row in group), f"conflicting host data in {h}")
        result[h] = ("+".join(str(row[0]) for row in group), *group[0][2:])
    return result


def host_data(raw, method, source, anchor=ANCHOR):
    rows = []
    for n, line in enumerate((raw / "host_data.dat").read_text().splitlines(), 1):
        cols = line.partition("#")[0].split()
        if cols[3:6] == [method, anchor, source] and cols[0] in (*HOSTS, anchor):
            rows.append((cols[0], (n, D(cols[1]), D(cols[2]))))
    return unique(rows)


def extract(raw):
    c_events, t_events, (cref, cz, tref, geom, tz) = paper_events(raw)
    c, t = host_rows(c_events), host_rows(t_events)
    require(list(dict.fromkeys(row[0] for row in t_events)) == list(HOSTS), "F25 axis order")
    hc = host_data(raw, "ceph_hst", "R22")
    ht = host_data(raw, "trgb_jwst", "CCHP")
    anchors = [line.split() for line in (raw / "anchors.dat").read_text().splitlines()]
    require([r for r in anchors if r[:1] == [ANCHOR]] == [[ANCHOR, "0", str(geom)]], "H0DN geometry")
    require((cref, tref, geom, cz, tz) == tuple(map(D, ("29.398", "29.397", ".032", ".025", ".025"))),
            "published reference constants")
    require(hc[ANCHOR][1:] == (D("29.4"), cz) and ht[ANCHOR][1:] == (D("29.4"), D(".035")),
            "H0DN reference placeholders and anchor errors")
    records = []
    for h, sne in HOSTS.items():
        cr, mc, reported, mask = c[h]
        tr, mt, st, tmask = t[h]
        cline, check_c, sc = hc[h]
        tline, check_t, check_st = ht[h]
        require((mc, mt, st, mask) == (check_c, check_t, check_st, tmask), f"release disagreement {h}")
        records.append(dict(host=h, sn="+".join(sne), r24_row=cr, f25_row=tr,
                            dn_c_line=cline, dn_t_line=tline, C=mc, s_reported=reported,
                            a=sc, T=mt, b=st, jagb7=int(mask), d=(mc - cref) - (mt - tref)))
    return records, tuple(map(float, (geom, cz, tz)))


def compare_reference(rows, std):
    axes = "cchp_r24_paired.axes.json"
    table = "cchp_r24_paired.table.json"
    check_reference(std, [axes, table], ["std.astronomy.ladder.same_host", "std.cosmology.same_host"])
    data = read_json(std / "data" / table)
    verify(std / "data" / axes, data["axis_manifest_sha256"])
    items = read_json(std / "data" / axes)["items"]
    cols = ("C", "s_reported", "a", "T", "b", "jagb7")
    require(data["columns"] == ["mu_ceph_r24_printed", "sigma_ceph_r24_reported",
            "sigma_ceph_h0dn_host", "mu_trgb_f115w", "sigma_trgb_host", "in_jagb7"], "column order")
    for n, (r, a, v) in enumerate(zip(rows, items, data["rows"], strict=True), 1):
        h = r["host"]
        require(a == dict(id=h, role="local_ladder.ceph_minus_trgb", unit="mag", coordinate=f"h={n}"),
                f"axis mismatch {h}")
        expected = dict(zip(data["columns"], (str(r[k]) for k in cols), strict=True))
        require(v == dict(label=h, values=expected), f"std mismatch {h}")


def network(raw, pairs, out):
    """Rebuild the overlapping H0DN block. Retain the null-space data too."""
    config = (raw / "config.ini").read_text()
    require("host_exclude_list = *jagb*, *mira*, b25, SMC" in config.splitlines(), "H0DN selection")
    anchors = (ANCHOR, "LMC", "MW")
    tables = {a: host_data(raw, "ceph_hst", "R22", a) for a in (*anchors, "SMC")}
    geo = unique((t[0], float(t[2])) for line in (raw / "anchors.dat").read_text().splitlines()
                 if (t := line.split()) and t[0] in anchors)
    tip = host_data(raw, "trgb_jwst", "CCHP")
    n = len(HOSTS)
    # Factor columns: host measurement (shared between anchors), geometry, method/anchor.
    hms = np.diag([float(r["a"]) for r in pairs] + [float(r["b"]) for r in pairs])
    factor = np.zeros((4*n, 2*n+3+4))
    data = []
    for j, a in enumerate((*anchors, ANCHOR)):
        table = tables[a] if j < 3 else tip
        method = 0 if j < 3 else n
        for i, h in enumerate(HOSTS):
            ii = j*n+i
            data.append(table[h][1])
            require(float(table[h][2]) == hms[method+i, method+i], f"host-error reuse {a} {h}")
            factor[ii, method+i] = hms[method+i, method+i]
            factor[ii, 2*n+anchors.index(a)] = geo[a]
            factor[ii, 2*n+3+j] = float(table[a][2])
    require(np.linalg.matrix_rank(factor[:3*n]) == n+2, "three-anchor Cepheid rank")
    pair = np.c_[np.eye(n), np.zeros((n, 2*n)), -np.eye(n)]
    load = pair @ factor
    require(not load[:, 2*n:2*n+3].any(), "non-cancelling direct geometry")
    np.testing.assert_allclose(load @ load.T, np.diag(np.sum(hms.diagonal().reshape(2, n)**2, axis=0))
                               + .025**2 + .035**2, rtol=0, atol=1e-17)
    result = []
    for i, h in enumerate(HOSTS):
        row = dict(host=h)
        for j, a in enumerate(tables):
            line, mu, _ = tables[a][h]
            row.update({a+"_line": line, a+"_mu": mu})
            if j in (1, 2):
                indices = [i, j*n+i, 0, j*n]
                signs = [1, -1, -1, 1]
                np.testing.assert_allclose(signs @ factor[indices], 0, rtol=0, atol=1e-17)
                row[a+"_rectangle_mmag"] = int(1000*sum(s*data[k] for s,k in zip(signs, indices, strict=True)))
        result.append(row)
    evidence("anchor_reuse.csv", result, out)
    tests = [r[a+"_rectangle_mmag"] for r in result[1:] for a in anchors[1:]]
    print(f"H0DN ten-host block: {np.count_nonzero(tests)}/18 nonzero null contrasts, "
          f"max={max(map(abs, tests))} mmag")


def contrast_covariance(a, b, geometry, cz, tz, rho):
    require(rho is not None, "unknown dependence needs an explicit working model")
    require(-1 < rho < 1 and len(a) == len(b), "invalid host correlation or axes")
    n = len(a)
    host = np.diag(np.r_[a, b] ** 2)
    cross = np.diag(rho * a * b)
    host[:n, n:] = host[n:, :n] = cross
    loadings = np.repeat([[geometry, cz, 0.0], [geometry, 0.0, tz]], n, axis=0)
    difference = np.c_[np.eye(n), -np.eye(n)]
    common = difference @ loadings
    require(not common[:, 0].any(), "geometric reference did not cancel")
    return difference @ host @ difference.T + common @ common.T


def inferred_shifts(x):
    """Changes to inferred moduli have the opposite sign from true-minus-inferred corrections."""
    require(0 <= x <= 0.35, "screened model domain")
    c = -11.25 * log10(1 + x)
    t = -2.5 * log10((1 - 0.04663 * (1 + x)**8.389) / (1 - 0.04663))
    return c, t


def screened(x):
    c, t = inferred_shifts(x)
    return c - t


def scores(rows, anchor, rho=0.0):
    a, b, d = (np.array([float(r[k]) for r in rows]) for k in ("a", "b", "d"))
    cov = contrast_covariance(a, b, *anchor, rho)
    weights = 1 / (a*a + b*b - 2*rho*a*b)
    mean = np.average(d, weights=weights)
    variance = 1 / weights.sum() + anchor[1]**2 + anchor[2]**2
    scatter = weights @ (d - mean)**2
    verify(CANDIDATE / "candidate.plumb", "5c9058a9ad9c65a7c0b3d763331749b64ed7d869bb1af0d8fdc925617cde5f58")
    verify(CANDIDATE / "witness.json", "2b31f6a238bd79b291f4fc8c6668f6ffe283dd2967476b6f699501b89690148a")
    primary = float(read_json(CANDIDATE / "witness.json")["x"])
    result = {}
    for x in (0, primary, 7/320):
        prediction = screened(x)
        residual = d - prediction
        chi2 = residual @ np.linalg.solve(cov, residual)
        np.testing.assert_allclose(chi2, scatter + (prediction - mean)**2 / variance, atol=1e-11, rtol=0)
        result[x] = chi2
    return mean, sqrt(variance), result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, help="directory for the source releases")
    parser.add_argument("--fetch", action="store_true", help="retrieve missing pinned sources")
    parser.add_argument("--pairs-only", action="store_true", help="only compare the two papers and H0DN to std")
    parser.add_argument("--std", type=Path, default=STUDY.parent / "plumb/std")
    parser.add_argument("--out", type=Path, help="write new CSV files here instead of checking tracked evidence")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    prepare(args.raw, PAIRS, args.fetch)
    rows, anchor = extract(args.raw)
    compare_reference(rows, args.std)
    evidence("pairs.csv", rows, args.out)
    mean, se, chi2 = scores(rows, anchor)
    print(f"Mean (C-29.398)-(T-29.397) = {mean:.9f} mag, working SE = {se:.9f} mag")
    for x, score in chi2.items():
        print(f"x={x}, predicted relative C minus T = {screened(x):.9f} mag, paired chi2={score:.9f}")
    if not args.pairs_only:
        prepare(args.raw, NETWORK, args.fetch)
        network(args.raw, rows, args.out)
        prepare(args.raw, tips.SOURCES, args.fetch)
        fields = tips.recheck(args.raw, rows, args.out)
        prepare(args.raw, edges.SOURCES, args.fetch)
        edges.recheck(args.raw, fields, args.out)
        prepare(args.raw, cepheids.SOURCES, args.fetch)
        prepare(args.raw, colour_fit.SOURCES, args.fetch)
        primary = float(read_json(CANDIDATE / "witness.json")["x"])
        feedback = colour_fit.recheck(args.raw, fields, rows, inferred_shifts(primary), args.out)
        by_host, order, observed, shared, _ = cepheids.recheck(args.raw, args.out)
        prepare(args.raw, optical.SOURCES, args.fetch)
        optical.recheck(args.raw, by_host, args.out)
        prepare(args.raw, ladder.SOURCES, args.fetch)
        prepare(args.raw, selection.SOURCES, args.fetch)
        selection.recheck(args.raw, by_host, args.out)
        ladder.recheck(args.raw, by_host, order, observed, shared, rows, args.out, args.std, feedback)


if __name__ == "__main__":
    main()
