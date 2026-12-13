"""Test whether the public JWST aperture catalogues can supply the published tip samples."""

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
from scipy.spatial import cKDTree

from archive import url
from edges import SOURCES, ell_radius, in_ellipse, read_catalogue
from inputs import ANCHOR, HERE, HOSTS, evidence, prepare, require, unique, verify
from tips import SOURCES as TIP_SOURCES, read_masks

PINS = {
    "aperture_inputs.csv": "da98b5ec4b34debb2b4a813c6660e112b89f1cf402cf1558cc42458da7d9c1a1",
    "cchp_inputs.csv": "11536a199864eced9579881df95ee42498a3e1243f9c3300915acf747e2416e7",
    "mast_jwst.csv": "97e8ec6cfed6f4ba44c7b7e86a0a16ce5d5baae3a0861411c66daf6345e9af8e",
    "tip_fields.csv": "928841f293b9147671157c36ce258e82154ee8c519c18b91515fb672d13d7380",
}


def index(name, key="field"):
    path = HERE / name
    verify(path, PINS[name])
    with path.open() as stream:
        return unique((r[key], r) for r in csv.DictReader(stream))


def sources(raw, fetch):
    field = index("mast_jwst.csv")
    tips = index("tip_fields.csv")
    products = index("aperture_inputs.csv", "product")
    old = index("cchp_inputs.csv", "product")
    expected = {r[k] + "_cat.ecsv": h for h, r in field.items() for k in ("SW_product", "LW_product")}
    require(expected == {p: r["field"] for p, r in products.items()} and len(products) == 26 and
            {h: t["LW"] for h, t in tips.items()} == {h: f["LW"] for h, f in field.items()},
            "the two filters of each GO 1995 field are required")
    require(set(old) == {f"15121835_{h.lower()}.csv" for h in (*HOSTS, ANCHOR)}, "CCHP source list")
    prepare(raw, {**SOURCES, "Hoyt.pdf": TIP_SOURCES["Hoyt.pdf"]}, fetch)

    def download(name):
        if name in old:
            address = "https://zenodo.org/records/15121835/files/" + name.split("_")[1] + "?download=1"
            prepare(raw, {name: (address, old[name]["sha256"])}, fetch)
        else:
            prepare(raw, {name: (url(name), products[name]["sha256"])}, fetch)
            require((raw / name).stat().st_size == int(products[name]["bytes"]), f"length {name}")

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(download, [*old, *products]))
    return field, tips


def confirm_reissue(raw, archive):
    for h in (*HOSTS, ANCHOR):
        new = np.genfromtxt(raw / f"15121835_{h.lower()}.csv", delimiter=",", names=True)
        with archive.open(f"abiglee7-CCHP-JAGB-2199e79/{h.lower()}.csv") as stream:
            header = stream.readline().decode().strip().split(",")
            old = np.genfromtxt(stream, delimiter=",", names=["index"]+header[1:])
        require(set(new.dtype.names) == set(header[1:]), f"reissued columns {h}")
        for k in new.dtype.names:
            if k == "RGC":
                np.testing.assert_allclose(new[k], old[k], atol=.0005, rtol=0)
            else:
                np.testing.assert_array_equal(new[k], old[k])


@dataclass
class Apertures:
    label: np.ndarray
    sky: np.ndarray
    mag: np.ndarray
    snr: np.ndarray
    unresolved: np.ndarray
    offset: float


def catalogue(path):
    keys = ("label", "sky_centroid.ra", "sky_centroid.dec", "aper_total_flux", "aper_total_flux_err",
            "aper_total_abmag", "aper_total_vegamag", "is_extended")
    rows, meta = [], []
    with path.open() as stream:
        for line in stream:
            if not line.startswith("#"):
                break
            meta.append(line)
        header = line.split()
        columns = [header.index(k) for k in keys]
        require(len(header) == len(set(header)) == 59 and "jwst: 3.0.0," in "".join(meta), f"schema {path}")
        for line in stream:
            fields = line.split()
            require(len(fields) == len(header) and fields[columns[-1]] in ("True", "False"), "ECSV entry")
            rows.append([fields[i] for i in columns[:-1]] + [fields[columns[-1]] == "False"])
    offset = float(re.search(r"\{abvega_offset: ([0-9.]+)\}", "".join(meta)).group(1))
    label, ra, dec, flux, err, ab, vega, point = np.asarray(rows, dtype=float).T
    sky = np.column_stack((ra, dec))
    require(len(set(label)) == len(rows) and np.all(label == label.astype(int)) and np.isfinite(sky).all(),
            f"ambiguous labels or positions {path}")
    ok = flux > 0
    require(np.array_equal(ok, np.isfinite(vega)) and np.all(err[ok] > 0), f"aperture fluxes {path}")
    np.testing.assert_allclose(ab[ok], 8.90-2.5*np.log10(flux[ok]), atol=1e-10, rtol=0)
    np.testing.assert_allclose(ab[ok]-vega[ok], offset, atol=1e-6, rtol=0)
    return Apertures(label.astype(int), sky, vega, flux/err, point.astype(bool), offset)


def band_bounds(row, extra=0.):
    """Project the tilted colour-magnitude ellipse onto m115 and mLW = m115 − colour."""
    m, c, a, b, slope, ebv = (float(row[k]) for k in
                              ("m115", "colour", "ellipse_a", "ellipse_b", "field_slope", "E_BV"))
    require(a >= b > 0 and min(extra, ebv) >= 0, "invalid photometric interval")
    t = np.hypot(slope, 1)
    sw = np.hypot(a*slope, b)/t + extra
    lw = np.hypot(a*(slope-1), b*(slope+1))/t + extra
    A = .86*ebv
    return (m+A-sw, m+A+sw), (m-c-lw, m-c+lw+A)


def candidates(x, y, shift=(0., 0.)):
    scale = 3600*np.array([np.cos(np.radians(np.mean(x[:, 1]))), 1.])
    origin = np.mean(x, axis=0)
    a, b = (x-origin)*scale + shift, (y-origin)*scale
    d, j = cKDTree(b).query(a)
    k = cKDTree(a).query(b)[1]
    i = np.where((k[j] == np.arange(len(a))) & (d <= .15))[0]
    return i, j[i], d[i], b[j[i]]-a[i]


def spatial_limit(x, y, radius):
    """Upper bound allowing any one-to-one pairing with the specified separation."""
    if not len(x) or not len(y):
        return 0
    scale = 3600*np.array([np.cos(np.radians(np.mean(x[:, 1]))), 1.])
    a, b = x*scale, y*scale
    na = np.sum(cKDTree(b).query(a)[0] <= radius)
    nb = np.sum(cKDTree(a).query(b)[0] <= radius)
    return min(na, nb)


def aperture_counts(sw, lw, row, disk):
    h = row["field"]
    i, j, d, offset = candidates(sw.sky, lw.sky)
    A = .86*float(row["E_BV"])
    m, c = sw.mag[i]-A, sw.mag[i]-lw.mag[j]
    tip = in_ellipse(m, c, row)[0]
    shifted = in_ellipse(m, c-A, row)[0]
    match = d <= .10
    cut = row["halo_arcmin"]
    keep = ell_radius(sw.sky[i], disk) >= float(cut) if cut[0].isdigit() else np.ones(len(i), dtype=bool)
    good = sw.unresolved[i] & lw.unresolved[j] & (sw.snr[i] >= 5) & (lw.snr[j] >= 5)

    def possible(extra):
        bands = band_bounds(row, extra)
        return [cat.sky[(cat.mag >= lo) & (cat.mag <= hi)] for cat, (lo, hi) in zip((sw, lw), bands, strict=True)]

    nsw, nlw = map(len, possible(0.))
    padded = possible(.1)
    dx, dy = np.median(offset[match], axis=0)
    summary = dict(field=h, SW=len(sw.sky), LW=len(lw.sky), SW_ab_vega=sw.offset, LW_ab_vega=lw.offset,
                   SW_range=nsw, LW_range=nlw, upper=min(nsw, nlw), upper_pad_0p1=min(map(len, padded)),
                   pad_near_0p15=spatial_limit(*padded, .15), pad_near_0p50=spatial_limit(*padded, .5),
                   paper_n=row["n_fit"], pairs=match.sum(), sep_arcsec=f"{np.median(d[match]):.4f}",
                   dx_arcsec=f"{dx:.4f}", dy_arcsec=f"{dy:.4f}",
                   pairs_shift1=np.sum(candidates(sw.sky, lw.sky, (1., 0.))[2] <= .1),
                   CMD_0p05=np.sum((d <= .05) & tip), CMD_0p10=np.sum(match & tip),
                   CMD_0p15=tip.sum(), CMD_colour=np.sum(shifted & match),
                   outside="" if cut == "N/A" else np.sum(match & tip & keep),
                   quality="" if cut == "N/A" else np.sum(match & tip & keep & good))
    require(tip.sum() <= min(nsw, nlw), f"projection must enclose every match {h}")
    selected = []
    for k in np.flatnonzero(tip | shifted):
        selected.append(dict(field=h, SW_label=sw.label[i[k]], LW_label=lw.label[j[k]],
                             separation=f"{d[k]:.5f}", m115=f"{m[k]:.5f}", colour=f"{c[k]:.5f}",
                             snr115=f"{sw.snr[i[k]]:.2f}", snrLW=f"{lw.snr[j[k]]:.2f}",
                             ellipse=int(tip[k]), ellipse_colour=int(shifted[k]), good=int(good[k]),
                             outside="" if cut == "N/A" else int(keep[k])))
    return summary, selected

def recover(archive, sw, lw, row, disk):
    # The red-only host files cannot supply tip members.
    [(_, labels, sky, mag, colour)] = [r for r in read_catalogue(archive, ANCHOR) if r[0] == row["LW"]]
    selected = (ell_radius(sky, disk) >= float(row["halo_arcmin"])) & in_ellipse(
        mag-.86*float(row["E_BV"]), colour, row)[0]
    results = []
    for mode in ("native", "translated", "translated_plus_1"):
        data = dict(field=row["field"], mode=mode, n=selected.sum())
        valid = np.ones(len(labels), dtype=bool)
        for k, cat, ref in (("SW", sw, mag), ("LW", lw, mag-colour)):
            shift = np.zeros(2)
            if mode != "native":
                shift = np.median(candidates(sky, cat.sky)[3], axis=0)
            if mode == "translated_plus_1":
                shift[0] += 1
            u, v, d, _ = candidates(sky, cat.sky, shift)
            use = selected[u] & (d <= .1) & np.isfinite(cat.mag[v])
            ids = np.full(len(labels), -1, dtype=int)
            ids[u[use]] = v[use]
            valid &= ids >= 0
            delta = cat.mag[v[use]]-ref[u[use]]
            data[k+"_dx"] = f"{shift[0]:.4f}"
            data[k+"_dy"] = f"{shift[1]:.4f}"
            data[k+"_matches"] = len(delta)
            data[k+"_dmag"] = f"{np.median(delta):.4f}" if len(delta) else ""
        data["both"] = valid.sum()
        results.append(data)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--fetch", action="store_true", help="download ECSV and CCHP catalogues")
    parser.add_argument("--out", type=Path, help="empty directory for a fresh export")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    field, tips = sources(args.raw, args.fetch)
    masks = read_masks(args.raw)
    rows, selected, matched = [], [], []
    with ZipFile(args.raw / "CCHP-JAGB.zip") as archive:
        confirm_reissue(args.raw, archive)
        for h, row in tips.items():
            disk = masks[h if h in HOSTS else "N4258-Halo"]
            sw, lw = (catalogue(args.raw / (field[h][key]+"_cat.ecsv")) for key in ("SW_product", "LW_product"))
            summary, stars = aperture_counts(sw, lw, row, disk)
            rows.append(summary)
            selected.extend(stars)
            if h in ("N4258-In", "N4258-Out"):
                matched.extend(recover(archive, sw, lw, row, disk))
            print(f"{h} published {row['n_fit']}, band upper limit {summary['upper']}, "
                  f"matched in ellipse {summary['CMD_0p10']}")
    evidence("jwst_apertures.csv", rows, args.out)
    evidence("aperture_stars.csv", selected, args.out)
    evidence("aperture_overlap.csv", matched, args.out)


if __name__ == "__main__":
    main()
