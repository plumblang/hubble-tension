"""Read the calibrated science planes and check their flux scale against MAST detections."""

import base64
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
import sep

from apertures import index
from archive import url
from inputs import HERE, prepare, require, unique, verify

PINS = "562c6679174e8ac3b31d07ceb180b60eecee50d9f932e068936d0b7486a22e77"
CHUNK = 24_000_000


def sources(raw, fetch, short_only=False):
    field = index("mast_jwst.csv")
    tips = index("tip_fields.csv")
    ecsv = index("aperture_inputs.csv", "product")
    path = HERE / "mosaic_inputs.csv"
    verify(path, PINS)
    with path.open() as stream:
        products = unique((r["product"], r) for r in csv.DictReader(stream))
    expected = {r[k] + "_i2d.fits": h for h, r in field.items() for k in ("SW_product", "LW_product")}
    require(expected == {p: r["field"] for p, r in products.items()} and len(products) == 26 and
            {h: t["LW"] for h, t in tips.items()} == {h: f["LW"] for h, f in field.items()},
            "incomplete GO 1995 mosaic list")
    target = raw / "mosaics"
    if fetch:
        target.mkdir(exist_ok=True, parents=True)

    def download(name):
        r = products[name]
        cache = target / (name+".sci")
        cat = name.removesuffix("_i2d.fits")+"_cat.ecsv"
        prepare(raw, {cat: (url(cat), ecsv[cat]["sha256"])}, fetch)
        size = int(r["bytes"])
        if fetch and not cache.exists():
            print(f"Fetching {name} up to byte {size-1}", flush=True)
            with NamedTemporaryFile(dir=target) as tmp:
                for start in range(0, size, CHUNK):
                    end = min(start+CHUNK, size)
                    data = subprocess.check_output(
                        ["curl", "-fsSL", "--proto", "=https", "--max-time", "180", "--retry", "3",
                         "--max-filesize", str(end-start), "--range", f"{start}-{end-1}", url(name)],
                        timeout=740)
                    require(len(data) == end-start, f"short range {name} at {start}")
                    tmp.write(data)
                tmp.flush()
                verify(Path(tmp.name), r["sha256"])
                cache.hardlink_to(tmp.name)
        require(cache.stat().st_size == size, f"mosaic size {name}")
        verify(cache, r["sha256"])

    selected = [r["SW_product"]+"_i2d.fits" for r in field.values()] if short_only else products
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(download, selected))
    return field, tips


@dataclass
class Mosaic:
    band: str
    wcs: WCS
    pixels: np.ndarray
    jy: float
    ab_vega: float
    radii: np.ndarray
    corrections: np.ndarray
    inner: float
    outer: float
    ref: np.ndarray

    def magnitude(self, jy):
        return 8.90-self.ab_vega-2.5*np.log10(np.where(jy > 0, jy, np.nan))

    def brightness(self, mag):
        return 10**((8.90-self.ab_vega-mag)/2.5)/self.jy


def metadata(path):
    keys = ("label", "xcentroid", "ycentroid", "sky_centroid.ra", "sky_centroid.dec",
            "aper_bkg_flux", "aper_total_flux", "aper_total_flux_err", "nn_dist", "is_extended")
    rows, meta = [], []
    with path.open() as stream:
        for line in stream:
            if not line.startswith("#"):
                break
            meta.append(line)
        header = line.split()
        columns = [header.index(k) for k in keys]
        require(len(header) == len(set(header)) == 59, f"unexpected columns {path}")
        for line in stream:
            t = line.split()
            require(len(t) == len(header) and t[columns[-1]] in ("True", "False"), f"catalogue row {path}")
            rows.append([t[k] for k in columns[:-1]] + [t[columns[-1]] == "True"])
    meta = "".join(meta)
    # Only the three bounded numeric arrays are needed. Do not execute YAML tags.
    pattern = r"    (\w+): !numpy.ndarray\s+# +buffer: !!binary \|\s+# +(\S+)\s+# +dtype: (\w+)"
    arrays = {}
    for key, encoded, dtype in re.findall(pattern, meta):
        require(key not in arrays and dtype in ("float32", "int64"), "unexpected calibration data")
        payload = base64.b64decode(base64.b64decode(encoded, validate=True), validate=True)
        arrays[key] = np.frombuffer(payload, dtype="<f4" if dtype == "float32" else "<i8").astype(float)
    require(set(arrays) == {"aperture_corrections", "aperture_ee", "aperture_radii"} and
            all(a.shape == (3,) for a in arrays.values()), "missing aperture calibration")
    np.testing.assert_array_equal(arrays["aperture_ee"], [30, 50, 70])
    off = float(re.search(r"\{abvega_offset: ([0-9.]+)\}", meta).group(1))
    inner, outer = [float(re.search(r"bkg_aperture_"+k+r"_radius: ([0-9.]+)", meta).group(1))
                    for k in ("inner", "outer")]
    return off, arrays["aperture_radii"], arrays["aperture_corrections"], inner, outer, np.asarray(rows, float)


def read_plane(raw, product):
    path = raw / "mosaics" / (product+"_i2d.fits.sci")
    with path.open("rb") as stream:
        pri, sci = fits.Header.fromfile(stream), fits.Header.fromfile(stream)
        offset = stream.tell()
    h, w = sci["NAXIS2"], sci["NAXIS1"]
    require(pri["TELESCOP"] == "JWST" and int(pri["PROGRAM"]) == 1995 and
            pri["CAL_VER"] == "3.0.0" and pri["CRDS_CTX"] == "jwst_1584.pmap" and
            pri["FILTER"].lower() == product.split("-")[-1], f"calibration {product}")
    require(sci["EXTNAME"] == "SCI" and sci["BUNIT"] == "MJy/sr" and sci["BITPIX"] == -32 and
            sci.get("BSCALE", 1) == 1 and sci.get("BZERO", 0) == 0 and
            0 < w*h < 100_000_000 and path.stat().st_size == offset+4*w*h, f"image axes {product}")
    pixels = np.memmap(path, mode="r", offset=offset, dtype=">f4", shape=(h, w)).astype("f4")
    return Mosaic(pri["FILTER"], WCS(sci, fix=False), pixels, 1.e6*sci["PIXAR_SR"],
                  *metadata(raw / (product+"_cat.ecsv")))


def check_flux(image, field):
    label, x, y, ra, dec, bkg, total, err, nn, extended = image.ref.T
    require(len(label) == len(set(label)), "repeated source")
    xy = image.wcs.all_world2pix(np.column_stack((ra, dec)), 0)
    offset = np.hypot(xy[:, 0]-x, xy[:, 1]-y)
    r = image.radii[2]
    ap = sep.sum_circle(image.pixels, x, y, r, subpix=0)[0]
    recovered = (ap*image.jy-bkg*np.pi*r*r)*image.corrections[2]
    ok = np.isfinite(recovered) & (total > 0) & (total/err >= 5) & (extended == 0)
    require(ok.any() and np.max(offset) < 1.e-5, f"catalogue astrometry {field}")
    difference = abs(recovered[ok]/total[ok]-1)
    return dict(field=field, band=image.band, n=len(x), checked=ok.sum(), wcs_max_pix=f"{max(offset):.3g}",
                pixel_sr=f"{image.jy/1.e6:.10g}", radius50=f"{image.radii[1]:.6f}", radius70=f"{r:.6f}",
                cor50=f"{image.corrections[1]:.7f}", cor70=f"{image.corrections[2]:.7f}",
                annulus=f"{image.inner:g}-{image.outer:g}", p50_rel=f"{np.median(difference):.4g}",
                p99_rel=f"{np.percentile(difference, 99):.4g}", max_rel=f"{max(difference):.4g}")
