"""Independent optical period-luminosity and abundance checks for NGC 4258."""

import pickletools
import re
from zipfile import ZipFile

import numpy as np
from scipy.optimize import brentq

from cepheids import Y22, candidates, lines, previous
from inputs import ANCHOR, ARXIV, evidence, page, require, unique

SOURCES = {
    "Yuan.pdf": (ARXIV + "2203.06681v1", "21d42a8b27a74fc943ffa87a3cc330a4d76555faf3eb322c3e80635774743073"),
    "y22_t4.mrt": (Y22 + "4_mrt.txt", "2de77be3cbe3f380afb8a6940066e023dee8f45548938c8c5e7db19660a7e5c9"),
    "B11.pdf": (ARXIV + "1101.0369v1", "c1065feb56c04561d74bc3b9a8589cf425f3d4a55de95549969e036ae160bf2f"),
    "KD02.pdf": (ARXIV + "astro-ph/0206495v1", "ec0ad5d27c61c50b5772d1bc05c9463bc94e7029b161c386afa7f0b81e015930"),
    "T21.pdf": (ARXIV + "2102.07058v1", "2c18f0322ed436ffd3cf682e6cc6b3e9ae5285ba6a169c450b110f1d006dcef1"),
    "t21.polynomial": ("https://drive.usercontent.google.com/download?id=1Judh3GW3emjLOE6fk-sqken9yOfacDA7&export=download",
                       "f71165d8fd6b9d25a2348a791425e7e76210f4f19457598ef95feedbd4620ff1"),
}


def radius(ra, dec, use_center=False):
    ra0, dec0 = 15*(12+18/60+57.5/3600), 47+18/60+14.3/3600
    x = 7200*np.radians(ra-ra0)*np.cos(np.radians(dec0 if use_center else dec))
    y = 7200*np.radians(dec-dec0)
    angle = np.radians(150)
    return np.hypot(x*np.sin(angle)+y*np.cos(angle),
                    (x*np.cos(angle)-y*np.sin(angle))/np.cos(np.radians(72)))


def z94(ratio):
    require(np.all(np.asarray(ratio) > 0), "positive line ratio required")
    x = np.log10(ratio)
    return 9.265-.33*x-.202*x**2-.207*x**3-.333*x**4


def conversions(raw):
    labels = ("KK04", "PP04-N2", "PP04-O3N2", "T04", "M13-N2", "M13-O3N2", "D16", "C17-N2", "C17-O3N2")
    printed = [s.split() for n in (13, 14, 15) for s in page(raw / "T21.pdf", n).splitlines()
               if s.strip().startswith("Z94 ")]
    require(len(printed) == 9 and all(r[1:4] == ["8.4", "-", "9.3"] for r in printed), "T21 range")
    # Inspect literal floats only. Never unpickle the object array or run the supplied software.
    with ZipFile(raw / "t21.polynomial") as z:
        data = z.read("Polynomial/models/coefficients.npy")
    require(data[:8] == b"\x93NUMPY\x01\x00", "T21 array")
    offset = 10 + int.from_bytes(data[8:10], "little")
    items = [(o.name, value) for o, value, _ in pickletools.genops(data[offset:])]
    coefficients = {}
    for i, (op, key) in enumerate(items):
        if op != "BINUNICODE" or not key.endswith("_Z94") or key[2:-4] not in labels:
            continue
        name = key[2:-4]
        values = items[i+5:i+9]
        require(key == f"C_{name}_Z94" and name not in coefficients and
                [k for k, _ in values] == ["BINFLOAT"]*4, f"T21 constants {name}")
        coefficients[name] = np.array([v for _, v in values])
    for name, row in zip(labels, printed, strict=True):
        diff = np.array(row[-4:], float) - coefficients[name]
        np.testing.assert_array_equal(diff, [3000 if name == "D16" else 0, 0, 0, 0])
    return coefficients["PP04-O3N2"], np.mean([coefficients[k] for k in labels], axis=0)


def bresolin(raw):
    def table(n):
        rows = page(raw / "B11.pdf", n).partition("Note.")[0].splitlines()
        return unique((int(m[1]), m[2]) for line in rows if
                      (m := re.match(r"^\s*(\d{1,2})\s*\.[. ]+\s+(.+)$", line)))

    positions, flux = table(4), table(5)
    require(positions.keys() == flux.keys() == set(range(1, 37)), "B11 rows")
    stars = {}
    for i in positions:
        h, m, s, d, mm, ss = map(float, positions[i].split()[:6])
        ra = 15*(h + m/60 + s/3600)
        dec = d + mm/60 + ss/3600
        values = re.findall(r"(\d+\.?\d*)\s*±\s*[\d.]+", flux[i])
        o1, o2, o3, lr = map(float, (values[0], values[-5], values[-4], values[-3]))
        require(max(o1, o2, o3) < 1000 and 0 < lr < 1, f"invalid ratio {i}")
        stars[f"b{i}"] = ra, dec, o1, o2, o3, lr
    return stars


def gradient(r, z, error):
    require(len(r) > 2 and np.ptp(r) > 0 and np.all(error > 0), "insufficient gradient data")

    def fit(s):
        w = 1/np.hypot(error, s)
        par, cov = np.polyfit(r, z, 1, w=w, cov="unscaled")
        return par, cov, np.sum((w*(z-np.polyval(par, r)))**2)/(len(z)-2)

    scatter = brentq(lambda s: fit(s)[2]-1, 0, 1) if fit(0)[2] > 1 else 0.
    par, cov, _ = fit(scatter)
    return par[1], par[0], np.sqrt(cov[0, 0]), scatter


def nebulae(raw, out):
    groups = [(i, s.split()) for i, s in lines(raw / "y22_t4.mrt") if re.match(r"^[bn]\d+\s", s)]
    paper = [s.split() for s in page(raw / "Yuan.pdf", 12).splitlines() if re.match(r"^\s*[bn]\d+\s", s)]
    require(len(groups) == 52 and [t for _, t in groups] == paper and len({t[0] for _, t in groups}) == 52,
            "Yuan Table 4")
    b11 = bresolin(raw)
    require(set(b11) == {t[0] for _, t in groups if t[0].startswith("b")}, "B11 matches")
    eq = next(s for s in page(raw / "KD02.pdf", 20).splitlines() if "9.265" in s)
    require(all(v in eq for v in ("0.33 ", "0.202", "0.207", "0.333", "(8)")), "KD02 Eq. 8")
    pp, avg = conversions(raw)
    regions = []
    for line, t in groups:
        key, src = t[0], "+".join(t[8:]).replace(",", "")
        ra, dec, r, ratio, a, b, error = map(float, t[1:8])
        b_data = dict(sep_arcsec="", OII3727="", OIII4959="", OIII5007="", from_lines="", log_R23="")
        if key in b11:
            ra0, dec0, v1, v2, v3, log_r = b11[key]
            separation = np.hypot((ra-ra0)*np.cos(np.radians(dec0)), dec-dec0)*3600
            b_data.update(sep_arcsec=f"{separation:.5f}", OII3727=int(v1), OIII4959=int(v2),
                          OIII5007=int(v3), from_lines=f"{(v1+v2+v3)/100:.2f}", log_R23=f"{log_r:.2f}")
        inferred = z94(ratio)
        valid = 8.4 <= inferred <= 9.3
        consistent = (a+.005 >= z94(ratio+.005)) and (a-.005 <= z94(ratio-.005))
        regions.append(dict(id=key, yuan_line=line, source=src, **b_data, r_kpc=r, projected=f"{radius(ra,dec):.5f}",
                            fixed_dec=f"{radius(ra,dec,True):.5f}",
                            R23=t[4], Z94=t[5], PP04=t[6], s_Z=t[7], from_R23=f"{inferred:.6f}",
                            intervals_overlap=int(consistent),
                            T21_PP04=f"{np.polynomial.polynomial.polyval(inferred, pp):.6f}" if valid else "",
                            T21_mean=f"{np.polynomial.polynomial.polyval(inferred, avg):.6f}" if valid else ""))
    evidence("regions.csv", regions, out)
    r, a, b, e = (np.array([float(d[k]) for d in regions]) for k in ("r_kpc", "Z94", "PP04", "s_Z"))
    for label, abundances in (("Z94", a), ("PP04", b)):
        c, slope, se, scatter = gradient(r, abundances, e)
        print(f"Yuan {label} = {c:.6f} {slope:+.6f} r, slope SE {se:.6f}, inferred scatter {scatter:.6f}")

def pl_fit(logp, mag, error, slope):
    require(len(logp) > 2 and np.ptp(logp) > 0 and np.all(error > 0), "insufficient photometry")
    w = 1/error**2
    if slope is None:
        (slope, intercept), cov = np.polyfit(logp, mag, 1, w=np.sqrt(w), cov=True)
        s_slope, s_intercept = np.sqrt(np.diag(cov))
    else:
        intercept = np.average(mag - slope*logp, weights=w)
        s_slope = None
        s_intercept = np.sqrt(np.average((mag - slope*logp - intercept)**2, weights=w)/(len(logp)-1))
    scatter = np.sqrt(np.average((mag - slope*logp - intercept)**2, weights=w))
    return slope, s_slope, intercept, s_intercept, scatter


def recheck(raw, by_host, out):
    nebulae(raw, out)
    rows = [s.split() for _, s in lines(raw / "y22_t2.txt") if s.startswith("J")]
    targets = [s.split() for s in page(raw / "Yuan.pdf", 8).splitlines() if s.endswith("this work") and "N4258" in s]
    require(len(rows) == 669 and len(targets) == 5, "Yuan PLR rows")
    period, ra, dec, v, ev, i, ei = np.array([s[1:8] for s in rows], float).T
    logp = np.log10(period)
    w = i - 1.3*(v-i)
    sw = np.sqrt((2.3*ei)**2 + (1.3*ev)**2 + .085**2)
    all_rows = np.ones(len(rows), dtype=bool)
    _, catalog = previous(raw)
    require([s.name for s in catalog] == [r[0] for r in rows], "optical axis order")
    matches = candidates([s for s in by_host[ANCHOR] if s.index < 2574], catalog)[2]
    selected = matches.any(axis=0)
    require(selected.sum() == 424, "Yuan subset")
    samples = [("W", -3.310, w, sw, all_rows), ("W", None, w, sw, all_rows),
               ("W", -3.310, w, sw, (period >= 6) & (period <= 47)),
               ("F555W", -2.760, v, np.hypot(ev, .312), all_rows),
               ("F814W", -2.960, i, np.hypot(ei, .202), all_rows),
               ("W", -3.310, w, sw, selected), ("W", -3.310, w, sw, ~selected)]
    results = []
    for k, (label, slope, mag, error, mask) in enumerate(samples):
        a, sa, b, sb, scatter = pl_fit(logp[mask], mag[mask], error[mask], slope)
        published = targets[k] if k < len(targets) else None
        if published:
            require((published[3].split("±")[0], published[4].split("±")[0], published[5], published[6]) ==
                    (f"{a:.3f}", f"{b:.3f}", f"{scatter:.3f}", str(mask.sum())), f"Yuan Table 3 row {k}")
        results.append(dict(band=label, sample=published[2] if published else ("matched" if k == 5 else "remaining"),
                            n=mask.sum(), slope=f"{a:.7f}", s_slope="" if sa is None else f"{sa:.7f}",
                            intercept=f"{b:.7f}", s_intercept=f"{sb:.7f}", rms=f"{scatter:.7f}",
                            lo_P=f"{min(period[mask]):.3f}", hi_P=f"{max(period[mask]):.3f}",
                            tab_s_intercept=published[4].split("±")[1] if published else ""))
    evidence("optical_pl.csv", results, out)
    z = 8.771-.014*radius(ra, dec)
    weighted = w+3.31*logp
    (gamma, _), variance = np.polyfit(z, weighted, 1, w=1/sw, cov="unscaled")
    print(f"Yuan W mean Z {z.mean():.6f}, gamma {gamma:.6f}, fixed-weight SE {np.sqrt(variance[0,0]):.6f}")
