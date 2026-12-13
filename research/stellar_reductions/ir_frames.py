"""Recheck calibrated F160W pixels, errors and flags in the HST exposure inventory."""

from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
import hashlib
from html import unescape
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from astropy.io import fits
from astropy.wcs import WCS
import numpy as np

from archive import PREFIX, read_pins, url
from cepheids import SOURCES, release_rows
from inputs import HERE, prepare, require, unique, verify
from selection import SOURCES as STANDARDS

PINS = "c7c657a392efdd3b03ba07ef10eaecad5b3250b7de413930ea444f6f978e1bc0"
SIZE = 10_342_080  # through DQ, sometimes one block of the following header
FILES = ("https://www.stsci.edu/files/live/sites/www/files/home/hst/"
         "instrumentation/wfc3/data-analysis/")
CALIB = {
    "ir_wfc3_map.fits": (FILES+"pixel-area-maps/_documents/ir_wfc3_map.fits",
                         "6661d199912dbf0ceccae094ec3b647529e16cee2749337f3a440ed71d928163"),
    "ir_ee_corrections.csv": (FILES+"photometric-calibration/ir-encircled-energy/_documents/ir_ee_corrections.csv",
                              "ee85709038544b1c8fcd2614e7f17301e72f038f065948fae8777f925230bdb0"),
    "h16_t3.txt": STANDARDS["h16_t3.txt"],
    **{k: SOURCES[k] for k in ("table2.tex", "optical_wes_R22_for19fromR16.dat", "R22_orig19_NIR.out")},
}
ZP_PAGE = "https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/photometric-calibration/ir-photometric-calibration"
ZP_SHA = "127fa51de63cd745e4270fcdc436ec1d6edd392c8bc34aa10064f4eb95d03ee2"
RADII = (.13, .26, .39)


def calibration(raw, fetch):
    prepare(raw, CALIB, fetch)
    path = raw/"ir_zp.txt"
    if not path.exists() and fetch:
        html = subprocess.check_output(
            ["curl", "-fsSL", "--proto", "=https", "--max-time", "90", "--retry", "2", ZP_PAGE],
            encoding="utf-8", timeout=280)
        rows = [" ".join(unescape(re.sub("<[^>]*>", "", row)).split())
                for row in re.findall(r"<tr\b[^>]*>.*?</tr>", html, flags=re.S)]
        header = "Filter PHOTPLAM PHOTBW ABMAG VEGAMAG STMAG ERROR PHOTFLAM ERR_PHOTFLAM"
        require("MJD = 55008" in html and "6 arcsec" in html and header in rows, "IR zero point definition")
        row, = [r for r in rows if r.startswith("F160W ")]
        with NamedTemporaryFile(dir=raw) as tmp:
            tmp.write((row+"\n").encode())
            tmp.flush()
            verify(Path(tmp.name), ZP_SHA)
            path.hardlink_to(tmp.name)
    verify(path, ZP_SHA)
    _, pivot, width, _, vega, _, _, flam, _ = path.read_text().split()
    with (raw/"ir_ee_corrections.csv").open() as stream:
        r, = [r for r in csv.DictReader(stream) if r["FILTER"] == "F160W"]
    ee = np.array([float(r[f"APER#{v}"])/float(r["APER#6.0"]) for v in RADII])
    with fits.open(raw/"ir_wfc3_map.fits") as hd:
        pam = hd[1].data.astype(float)
    require(pam.shape == (1014, 1014) and .95 < pam.min() < 1 < pam.max() < 1.04 and
            abs(float(r["PIVOT"])-float(pivot)) < .5, "invalid IR calibration")
    return pam, ee, tuple(map(float, (pivot, width, vega, flam)))


def sources(raw, fetch, host=None):
    pam, ee, zp = calibration(raw, fetch)
    path = HERE/"mast_hst_ir.csv"
    verify(path, "31b9e0ec83dbc0d932833c7a4d3b41e7f184a8151749d910be8738d77aeaf155")
    with path.open() as stream:
        visits = unique((r+"_flt.fits", v) for v in csv.DictReader(stream) for r in v["roots"].split("+"))
    path = HERE/"ir_inputs.csv"
    verify(path, PINS)
    with path.open() as stream:
        pins = unique((r["product"], r["sha256"]) for r in csv.DictReader(stream))
    headers = {n: h for n, h in read_pins().items() if n.endswith("_flt.fits")}
    require(visits.keys() == pins.keys() == headers.keys() and len(pins) == 200, "missing or extra F160W frame")
    if host is not None:
        visits = {n: r for n, r in visits.items() if r["host"] == host}
        require(visits, "host absent from IR inventory")
    if fetch:
        (raw/"ir").mkdir(exist_ok=True)

    def download(name):
        cache = raw/"ir"/(name+".dq")
        if not cache.exists() and fetch:
            with NamedTemporaryFile(dir=cache.parent) as tmp:
                if (raw/name).exists():
                    with (raw/name).open("rb") as f:
                        tmp.write(f.read(SIZE))
                else:
                    print(f"Fetching {name} up to byte {SIZE-1}", flush=True)
                    subprocess.run(["curl", "-fsSL", "--proto", "=https", "--range", f"0-{SIZE-1}",
                                    "--max-time", "120", "--retry", "3", "--max-filesize", str(SIZE),
                                    url(name)], stdout=tmp, check=True, timeout=490)
                tmp.flush()
                verify(Path(tmp.name), pins[name])
                cache.hardlink_to(tmp.name)
        verify(cache, pins[name])
        with cache.open("rb") as f:
            require(hashlib.sha256(f.read(PREFIX)).hexdigest() == headers[name], f"detector prefix {name}")

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(download, visits))
    return release_rows(raw)[0], visits, pam, ee, zp


@dataclass
class Frame:
    pri: fits.Header
    wcs: WCS
    zp: float
    sci: np.ndarray
    err: np.ndarray
    dq: np.ndarray

    @property
    def good(self):
        return (self.dq == 0) & np.isfinite(self.sci) & np.isfinite(self.err) & (self.err > 0)


def read(raw, name, visit, calibration):
    pivot, width, vega, flam = calibration
    with (raw/"ir"/(name+".dq")).open("rb") as f:
        p = fits.Header.fromfile(f)
        require(p["ROOTNAME"]+"_flt.fits" == name and str(p["PROPOSID"]) == visit["proposal"]
                and p["CAL_VER"] == "3.7.3 (Jan-07-2026)" and p["INSTRUME"] == "WFC3" and p["DETECTOR"] == "IR"
                and p["FILTER"] == "F160W" and p["PHOTCORR"] == "COMPLETE" and p["NAXIS"] == 0
                and p["IMPHTTAB"] == "iref$8ch15233i_imp.fits" and p["PFLTFILE"] == "iref$4ac1921li_pfl.fits"
                and abs(p["PHOTPLAM"]-pivot) < .01 and abs(p["PHOTBW"]-width) < .01, f"calibration {name}")
        planes = []
        for tag in ("SCI", "ERR", "DQ"):
            h = fits.Header.fromfile(f)
            require(h["EXTNAME"] == tag and h["EXTVER"] == 1 and h["BITPIX"] == (16 if tag == "DQ" else -32)
                    and h["NAXIS"] == 2 and h["NAXIS1"] == h["NAXIS2"] == 1014 and
                    h["BUNIT"] == ("UNITLESS" if tag == "DQ" else "ELECTRONS/S") and h.get("BZERO", 0) == 0
                    and h.get("BSCALE", 1) == 1, f"unexpected plane {name} {tag}")
            if tag == "SCI":
                w = WCS(h, fix=False)
            plane = np.fromfile(f, dtype=">i2" if tag == "DQ" else ">f4", count=1014**2)
            planes.append(plane.reshape(1014, 1014).astype(float if tag != "DQ" else np.int16))
            f.seek((-f.tell()) % 2880, 1)
        extra = f.read()
        require(f.tell() == SIZE and (not extra or (len(extra) == 2880 and extra.startswith(b"XTENSION="))),
                f"unexpected length {name}")
    return Frame(p, w, vega-2.5*np.log10(p["PHOTFLAM"]/flam), *planes)
