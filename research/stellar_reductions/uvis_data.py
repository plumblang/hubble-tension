"""Trace the complete GO 15145/15640 N5643 UVIS visit stacks to their input frames."""

from concurrent.futures import ThreadPoolExecutor
import csv
from html import unescape
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from astropy.io import fits
import numpy as np

from apertures import index
from archive import CAOM, filters, query, url
from cepheids import SOURCES, release_rows
from inputs import HERE, HOSTS, prepare, require, unique, verify
from ir_frames import FILES
import ladder
from mosaic_data import CHUNK, metadata

H = "N5643"
BANDS = ("F350LP", "F555W", "F814W")
PINS = "4e6242575dd7ff2bde4233811966aebf3493a79d07b0c647a67efd996fcf607d"
PAGE = ("https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/"
        "photometric-calibration/uvis-photometric-calibration")
ZP = "83fa1f7e7ff61fd445608505e57253d2ec5a595a77f4ded9650002838f81067b"
EE = {f"wfc3uvis{i}_aper_007_syn.csv": digest for i, digest in enumerate((
    "222dc1fc05a55d58221cf76b4d9edbe36fc41ff09f82d79fcbe59d9078cf6948",
    "57dfa01d79a27d4dd16bb69ee03ecc7bd104c7b2df1ab8ca0b7f8ef450f311e2"), 1)}


def calibration(raw, fetch):
    prepare(raw, {n: (FILES+"photometric-calibration/uvis-encircled-energy/_documents/"+n, d)
                  for n, d in EE.items()}, fetch)
    path = raw/"uvis_zp.txt"
    if fetch and not path.exists():
        html = subprocess.check_output(
            ["curl", "-fsSL", "--proto", "=https", "--max-time", "90", "--retry", "2", PAGE],
            encoding="utf-8", timeout=280)
        rows = [" ".join(unescape(re.sub("<[^>]*>", "", row)).split())
                for row in re.findall(r"<tr\b[^>]*>.*?</tr>", html, flags=re.S)
                if any(v in row for v in (*BANDS, "VEGAMAG"))]
        require("MJD 55008" in html and len(rows) == 8, "UVIS reference epoch")
        with NamedTemporaryFile(dir=raw) as tmp:
            tmp.write(("\n".join(rows)+"\n").encode())
            tmp.flush()
            verify(Path(tmp.name), ZP)
            path.hardlink_to(tmp.name)
    verify(path, ZP)
    lines = path.read_text().splitlines()
    result = {}
    for chip, name in enumerate(EE, 1):
        header, *block = lines[4*(chip-1):4*chip]
        require(header == f"UVIS {chip} PHOTPLAM PHOTBW ABMAG VEGAMAG STMAG ERROR PHOTFLAM ERR_PHOTFLAM",
                "UVIS zero point columns")
        with (raw/name).open() as stream:
            ee = unique((r["FILTER"], r) for r in csv.DictReader(stream) if r["FILTER"] in BANDS)
        for row in block:
            band, pivot, _, _, vega, _, _, flam, _ = row.split()
            r = ee[band]
            require(abs(float(pivot)-float(r["WAVELENGTH"])) < .001 and float(r["APER#6.0"]) == 1, name)
            result[band, chip] = (float(vega), float(flam), {k: float(r[f"APER#{k:.2f}"]) for k in (.08, .12, .16)})
    return result


def visits(raw, fetch):
    data = query(raw, fetch, "n5643_obs", "Caom.Filtered", columns=CAOM,
                 filters=filters(obs_collection=["HST"], proposal_id=["15145", "15640"],
                                 target_name=[H, "NGC-5643", "NGC5643"], filters=list(BANDS)))
    groups = unique((r["obsid"], r) for r in data if r["obs_id"].startswith("hst_"))
    require(len(groups) == 23 and sum(g["t_exptime"] for g in groups.values()) == 24741
            and all(g["instrument_name"] == "WFC3/UVIS" and g["filters"] in BANDS
                    and g["target_name"] in {H, "NGC-5643"} for g in groups.values()), "unexpected N5643 scope")
    products = query(raw, fetch, "n5643_products", "Caom.Products", obsid=",".join(map(str, groups)))
    files = {}
    for r in products:
        key = r["productSubGroupDescription"]
        if r["project"] != "CALWF3" or key not in ("FLC", "DRC"):
            continue
        name = r["productFilename"]
        group = groups[r["parent_obsid"]]
        require(name == f"{r['obs_id']}_{key.lower()}.fits" and name not in files and
                r["filters"] == group["filters"] and r["dataURI"] == "mast:HST/product/"+name
                and r["dataRights"] == "PUBLIC" and r["productType"] == "SCIENCE", name)
        files[name] = r
    rows = {}
    for gid, grp in groups.items():
        names = [name for name, r in files.items() if r["parent_obsid"] == gid]
        name, = [n for n in names if n.endswith("_drc.fits")]
        rows[name] = dict(group=grp, size=files[name]["size"], flc=sorted(n for n in names if n.endswith("_flc.fits")))
    require(len(files) == 85 and len(rows) == 23, "missing or repeated UVIS products")
    return dict(sorted(rows.items(), key=lambda row: row[1]["group"]["t_min"]))


def download(raw, fetch, rows):
    path = HERE/"uvis_inputs.csv"
    verify(path, PINS)
    with path.open() as stream:
        hashes = unique((r["product"], r) for r in csv.DictReader(stream))
    require({n: int(r["bytes"]) for n, r in hashes.items()} == {n: r["size"] for n, r in rows.items()},
            "unexpected UVIS inventory")
    target = raw/"uvis5643"
    if fetch:
        target.mkdir(exist_ok=True)

    def get(n):
        dest, size = target/n, rows[n]["size"]
        if fetch and not dest.exists():
            print(f"Fetching {n}", flush=True)
            with NamedTemporaryFile(dir=target) as tmp:
                for start in range(0, size, CHUNK):
                    end = min(start+CHUNK, size)
                    data = subprocess.check_output(
                        ["curl", "-fsSL", "--proto", "=https", "--max-time", "130", "--retry", "4",
                         "--max-filesize", str(end-start), "--range", f"{start}-{end-1}", url(n)], timeout=670)
                    require(len(data) == end-start, f"short range {n} at {start}")
                    tmp.write(data)
                tmp.flush()
                verify(Path(tmp.name), hashes[n]["sha256"])
                dest.hardlink_to(tmp.name)
        verify(dest, hashes[n]["sha256"])

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(get, hashes))


def catalogues(raw, fetch):
    sw = index("mast_jwst.csv")[H]["SW_product"]+"_cat.ecsv"
    prepare(raw, {**{k: SOURCES[k] for k in ("table2.tex", "optical_wes_R22_for19fromR16.dat", "R22_orig19_NIR.out")},
                  ladder.DATA: ladder.SOURCES[ladder.DATA], ladder.L: ladder.SOURCES[ladder.L],
                  sw: (url(sw), index("aperture_inputs.csv", "product")[sw]["sha256"])}, fetch)
    stars = release_rows(raw)[0][H]
    design = fits.getdata(raw/ladder.L).T
    period = 10.**(1.+design[[s.index for s in stars], 41].astype(float))
    require(len(stars) == 251 and all(abs(s.period-p) <= .5*10**(np.floor(np.log10(p))-3)
                                    for s, p in zip(stars, period, strict=True)), "period column")
    header, *entries = (raw/ladder.DATA).read_text().splitlines()
    require(header.split()[6] == "zHEL", "redshift column")
    obs = [t for line in entries if (t := line.split()) and t[0] in HOSTS[H]]
    z, = {float(t[6]) for t in obs}
    require(len(obs) == 4 and {t[0] for t in obs} == set(HOSTS[H]), "N5643 redshift IDs")
    return stars, period, z, metadata(raw/sw)[-1][:, 3:5]


def inspect(hd, name, row, calib):
    p, sci, weight, context = [b.header for b in hd[:4]]
    parent = row["group"]
    require(p["FILENAME"] == name == p["ASN_ID"].lower()+"_drc.fits" and p["TELESCOP"] == "HST"
            and p["INSTRUME"] == "WFC3" and p["DETECTOR"] == "UVIS" and str(p["PROPOSID"]) == parent["proposal_id"]
            and p["FILTER"] == parent["filters"] and p["CAL_VER"] == "3.8.0 (Aug-24-2026)"
            and all(p[k] == "COMPLETE" for k in ("PHOTCORR", "PCTECORR", "FLUXCORR", "DRIZCORR"))
            and abs(p["EXPSTART"]-parent["t_min"]) < 1.e-6 and abs(p["EXPTIME"]-parent["t_exptime"]) < .001,
            f"UVIS association {name}")
    require(sci["BUNIT"] == "ELECTRONS/S" and abs(p["PHOTFLAM"]/p["PHTFLAM1"]-1) < 1.e-5
            and abs(p["PHOTFLAM"]/sci["PHOTFLAM"]-1) < 1.e-5 and abs(p["D001SCAL"]-.03962) < 1.e-5,
            f"UVIS rate {name}")
    for plane, tag, bits in ((sci, "SCI", -32), (weight, "WHT", -32), (context, "CTX", 32)):
        require(plane["EXTNAME"] == tag and plane["BITPIX"] == bits and all(plane[k] == sci[k]
                for k in ("NAXIS1", "NAXIS2")) and plane["NAXIS"] == 2, f"UVIS plane {name} {tag}")
    require(p["NDRIZIM"] == 2*len(row["flc"]) and 2 <= len(row["flc"]) <= 3, f"input count {name}")
    ordered = []
    for i in range(1, p["NDRIZIM"]+1, 2):
        a, b = p[f"D{i:03d}DATA"], p[f"D{i+1:03d}DATA"]
        require(a.endswith("[sci,1]") and b == a[:-2]+"2]", "UVIS chip order")
        ordered.append(a.split("[")[0])
    require(sorted(ordered) == row["flc"] and abs(sum(p[f"D{i:03d}DEXP"] for i in
            range(1, p["NDRIZIM"]+1, 2))-p["EXPTIME"]) < .001, f"drizzle member mismatch {name}")
    vega, flam, _ = calib[p["FILTER"], 1]
    return dict(product=name, parent=parent["obs_id"], band=p["FILTER"], pid=p["PROPOSID"], date=p["DATE"],
                t=(p["EXPSTART"]+p["EXPEND"])/2, seconds=p["EXPTIME"], n_frame=len(ordered),
                roots="+".join(s.split("_")[0] for s in ordered), wcs=sci["WCSNAME"], flat=p["PFLTFILE"],
                imp=p["IMPHTTAB"], photflam=p["PHOTFLAM"], zp=vega-2.5*np.log10(p["PHOTFLAM"]/flam))
