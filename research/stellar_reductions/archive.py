"""Reconcile paper logs, archive associations and actual detector headers."""

import argparse
import csv
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile
from urllib.parse import urlencode

from astropy.io import fits
from astropy.time import Time

from cepheids import SOURCES, lines
from footprints import recheck
from inputs import ANCHOR, HERE, HOSTS, evidence, prepare, read_json, require, unique, verify
from tips import SOURCES as TIP_SOURCES

API = "https://mast.stsci.edu/api/v0"
CAOM = "obsid,obs_id,proposal_id,target_name,obs_collection,filters,t_exptime,instrument_name,t_min,calib_level"
NIRCAM = "filename,filter,targname,program,observtn,visit,detector,exp_type,date_obs,expstart,effexptm"
PROGRAMS = ["11570", "11577", "12880", "13646", "13647", "15145", "15640", "16198"]
PREFIX = 57600
PINS = "8e9d4d66650c2d75f0ec0b1ae10861d38e5052bdb97a6383612bf3ec5426ef58"


def query(raw, fetch, name, service, **params):
    path = raw / (name + ".json")
    if fetch and not path.exists():
        request = dict(service="Mast." + service, params=params, format="json", pagesize=50000, page=1)
        url = API + "/invoke?" + urlencode({"request": json.dumps(request)})
        with NamedTemporaryFile(dir=raw) as tmp:
            subprocess.run(["curl", "-fsSL", "--proto", "=https", "--max-time", "120",
                            "--retry", "2", url], stdout=tmp, check=True, timeout=370)
            tmp.flush()
            require(read_json(Path(tmp.name))["status"] == "COMPLETE", f"incomplete MAST response {name}")
            path.hardlink_to(tmp.name)
    doc = read_json(path)
    p = doc["paging"]
    require(doc["status"] == "COMPLETE" and p["page"] == p["pagesFiltered"] == 1
            and p["rowsFiltered"] == len(doc["data"]), f"truncated MAST response {path}")
    return doc["data"]


def filters(**values):
    return [dict(paramName=k, values=v) for k, v in values.items()]


def read_pins():
    path = HERE / "detectors.csv"
    verify(path, PINS)
    with path.open() as f:
        return unique((r["product"], r["sha256"]) for r in csv.DictReader(f))


def url(name):
    mission = "JWST" if name.startswith("jw0") else "HST"
    return f"{API}.1/Download/file?uri=mast:{mission}/product/{name}"


def download(raw, fetch, pins):
    target = raw / "headers"
    if fetch:
        target.mkdir(exist_ok=True, parents=True)

    def get(item):
        name, digest = item
        if name.endswith("_asn.fits"):
            prepare(raw, {name: (url(name), digest)}, fetch)
            return
        path = target / name
        if fetch and not path.exists():
            with NamedTemporaryFile(dir=target) as tmp:
                subprocess.run(["curl", "-fsSL", "--proto", "=https", "--max-time", "60",
                                "--retry", "2", "--max-filesize", str(PREFIX), "--range",
                                f"0-{PREFIX - 1}", url(name)], stdout=tmp, check=True, timeout=190)
                staged = Path(tmp.name)
                verify(staged, digest)
                path.hardlink_to(staged)
        require(path.stat().st_size == PREFIX, f"incomplete header {name}")
        verify(path, digest)

    with ThreadPoolExecutor(3) as pool:
        for i, _ in enumerate(pool.map(get, pins.items()), 1):
            if i % 200 == 0:
                print(f"{i}/{len(pins)} MAST products verified", flush=True)


def headers(raw, name):
    data = (raw / "headers" / name).read_bytes()
    p = fits.Header.fromstring(data)
    h = fits.Header.fromstring(data[len(p.tostring()):])
    require(p["FILENAME"] == name and h["EXTNAME"] == "SCI" and len(p.tostring()) +
            len(h.tostring()) <= PREFIX, f"invalid FITS headers {name}")
    return p, h


def hst_name(name):
    if name.startswith(("MESSIER-106-", "NGC4258", "N4258-")):
        return ANCHOR
    if name in ("M101F1", "M101F2"):
        return "M101"
    if name == "NGC4038-39-JH-1":
        return "N4038"
    label = re.sub("^NGC-?", "N", name)
    return label if label in HOSTS else None


def hst_products(raw, fetch, optical, groups):
    parents = unique((r["obsid"], r) for r in groups)
    response = query(raw, fetch, "hst_opt_products" if optical else "hstproducts",
                     "Caom.Products", obsid=",".join(str(i) for i in parents))
    entries = defaultdict(list)
    suffix = "_flc.fits" if optical else "_flt.fits"
    for r in response:
        name = r["productFilename"]
        if r["project"] not in ("CALWF3", "CALACS") or not name.endswith(suffix):
            continue
        parent = parents[r["parent_obsid"]]
        require(name == r["obs_id"] + suffix and r["filters"] == parent["filters"] and
                r["dataURI"] == "mast:HST/product/" + name and r["dataRights"] == "PUBLIC",
                f"product identity {name}")
        entries[parent["obs_id"]].append(r["obs_id"])
    require(set(entries) == {r["obs_id"] for r in groups}, "missing parent observation")
    return entries


def day(r):
    return Time(r["t_min"], format="mjd").iso.split(" ")[0]


def ir(raw, fetch, pins):
    data = query(raw, fetch, "hst_ids", "Caom.Filtered", columns=CAOM,
                 filters=filters(obs_collection=["HST"], proposal_id=PROGRAMS, filters=["F160W"]))
    groups = [r for r in data if r["obs_id"].startswith("hst_") and hst_name(r["target_name"])]
    members = hst_products(raw, fetch, False, groups)
    rows, seen = [], set()
    for r in sorted(groups, key=lambda x: (hst_name(x["target_name"]), x["obs_id"])):
        key = r["obs_id"]
        roots = sorted(members[key])
        require(r["instrument_name"] == "WFC3/IR" and r["filters"] == "F160W", key)
        total = 0.
        for root in roots:
            name = root + "_flt.fits"
            require(name in pins and name not in seen, f"unaccounted or repeated exposure {name}")
            seen.add(name)
            p, _ = headers(raw, name)
            require(str(p["PROPOSID"]) == r["proposal_id"] and p["FILTER"] == "F160W", name)
            total += p["EXPTIME"]
        require(abs(total - r["t_exptime"]) < .001, f"unequal F160W time {key}")
        rows.append(dict(host=hst_name(r["target_name"]), proposal=r["proposal_id"], date=day(r),
                         parent=key, target=r["target_name"], seconds=f"{total:.5f}", roots="+".join(roots)))
    require((len(groups), len(seen)) == (66, 200), "F160W inventory")
    return rows, seen


def optical_log(raw, fetch, pins):
    log = defaultdict(list)
    for i, line in lines(raw / "y22_t1.txt"):
        if line.startswith("F") and line[1].isdigit():
            f, _, date, dataset, band, t, n = line.split()
            log[dataset.lower()].append((i, f, date, band, float(t), int(n)))
    data = query(raw, fetch, "hst_optical", "Caom.Filtered", columns=CAOM,
                 filters=filters(obs_collection=["HST"], proposal_id=["9810", "16198"],
                                 filters=["F555W", "F814W", "F350LP"]))
    groups = [r for r in data if r["obs_id"] in log]
    members = hst_products(raw, fetch, True, groups)
    require(set(members) == set(log), "Yuan observation missing")
    rows, seen, gaps = [], set(), set()
    for r in sorted(groups, key=lambda x: x["obs_id"]):
        key = r["obs_id"]
        root_log = log[key]
        require(all(v[2:4] == (day(r), r["filters"]) for v in root_log), key)
        asn = key + "_asn.fits"
        if asn in pins:
            seen.add(asn)
            table = fits.getdata(raw / asn)
            require(list(table["MEMTYPE"]) == ["EXP-DTH", "EXP-DTH", "PROD-DTH"] and
                    table["MEMNAME"][-1].lower() == key and table["MEMPRSNT"].all(), asn)
            roots = [s.lower() for s in table["MEMNAME"][:-1]]
        else:
            roots = [key]
        require(set(members[key]) <= set(roots), f"extra association member {key}")
        gaps.update(set(roots) - set(members[key]))
        times, pos = [], []
        for root in roots:
            name = root + "_flc.fits"
            require(name in pins and name not in seen, f"unaccounted or repeated exposure {name}")
            seen.add(name)
            p, h = headers(raw, name)
            require(str(p["PROPOSID"]) == r["proposal_id"] and
                    r["filters"] in (p.get("FILTER"), p.get("FILTER1"), p.get("FILTER2")), name)
            times.append(p["EXPTIME"])
            pos.append((h["CRVAL1"], h["CRVAL2"]))
        require(abs(sum(times) - r["t_exptime"]) < .001, f"unequal optical time {key}")
        matches = [times.count(t) if n == 1 else int(n == len(times) and t == sum(times))
                   for _, _, _, _, t, n in root_log]
        require(min(matches) > 0, f"no matching exposure set {key}")
        rows.append(dict(dataset=key, proposal=r["proposal_id"], date=day(r), band=r["filters"],
                         lines="+".join(str(v[0]) for v in root_log), fields="+".join(v[1] for v in root_log),
                         roots="+".join(roots), missing_child="+".join(sorted(set(roots)-set(members[key]))),
                         seconds="+".join(f"{v:g}" for v in times),
                         sky1_deg="+".join(f"{a:.6f}/{d:.6f}" for a, d in pos),
                         sets_per_line="+".join(map(str, matches))))
    require((len(rows), len(seen)) == (98, 246) and gaps == {"iebi05b7q"}, "optical inventory")
    return rows, seen

def nircam_field(target):
    fields = {"NGC4258-HALO": "N4258-Halo", "NGC4258-INNER-DISK-FIX": "N4258-In",
              "NGC4258-OUTER-DISK": "N4258-Out", "MESSIER-101": "M101"}
    return fields[target] if target in fields else target.replace("NGC", "N")


def exposure_time(products, lw):
    # The 10 simultaneous detectors contribute only one integration time per exposure.
    detectors = unique((r["detector"], r) for r in products)
    expected = {f"NRC{module}{chip}": "F115W" if chip != "LONG" else lw
                for module in "AB" for chip in ("1", "2", "3", "4", "LONG")}
    require({k: r["filter"] for k, r in detectors.items()} == expected, "NIRCam coverage")
    times = {r["effexptm"] for r in detectors.values()}
    require(len(times) == 1, "NIRCam detector times")
    return times.pop()


def jwst(raw, fetch, pins):
    mosaics = query(raw, fetch, "jwst_caom", "Caom.Filtered", columns=CAOM,
                    filters=filters(obs_collection=["JWST"], proposal_id=["1995"]))
    products = query(raw, fetch, "jwst_all", "Jwst.Filtered.NIRCam", columns=NIRCAM,
                     filters=filters(program=["01995"]))
    with (HERE / "tip_fields.csv").open() as f:
        lw = unique((r["field"], r["LW"]) for r in csv.DictReader(f))
    groups = defaultdict(list)
    for r in mosaics:
        if r["instrument_name"] == "NIRCAM/IMAGE":
            obs = int(re.fullmatch(r"jw01995-o(\d+)_t\d+_nircam_clear-f\d+w", r["obs_id"])[1])
            groups[obs].append(r)
    by_obs, seen = defaultdict(lambda: defaultdict(list)), set()
    for r in products:
        name = r["filename"]
        if not name.endswith("_cal.fits"):
            continue
        require(name in pins and name not in seen and r["exp_type"] == "NRC_IMAGE", name)
        seen.add(name)
        p, _ = headers(raw, name)
        obs = r["observtn"]
        root = name.rsplit("_", 2)[0]
        require(int(p["PROGRAM"]) == r["program"] == 1995 and int(p["OBSERVTN"]) == obs
                and int(p["VISIT"]) == r["visit"] and p["FILTER"] == r["filter"]
                and p["DETECTOR"] == r["detector"] and p["EFFEXPTM"] == r["effexptm"]
                and root.startswith(f"jw01995{obs:03}{r['visit']:03}_")
                and name == f"{root}_{r['detector'].lower()}_cal.fits", name)
        by_obs[obs][root].append(r)
    rows = []
    for obs, group in sorted(groups.items()):
        sw, other = sorted(group, key=lambda x: x["filters"])
        field = nircam_field(sw["target_name"])
        require(sw["target_name"] == other["target_name"] and sw["filters"] == "F115W"
                and other["filters"] == lw[field], f"filter map {field}")
        exposures = by_obs[obs]
        total = sum(exposure_time(det, other["filters"]) for det in exposures.values())
        require(all(abs(total - r["t_exptime"]) < .001 for r in group), f"exposure time {field}")
        rows.append(dict(field=field, observation=obs, first_date=day(sw), LW=lw[field],
                         SW_product=sw["obs_id"], LW_product=other["obs_id"], n_exp=len(exposures),
                         seconds_per_band=f"{total:.3f}", roots="+".join(sorted(exposures))))
    require(len(seen) == 1200 and set(groups) == set(by_obs) and
            {r["field"] for r in rows} == set(lw), "GO 1995 inventory")
    return rows, seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--fetch", action="store_true", help="download MAST logs, associations and FITS prefixes")
    parser.add_argument("--out", type=Path, help="empty directory for a fresh export")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    pins = read_pins()
    prepare(args.raw, {k: SOURCES[k] for k in ("y22_t1.txt", "table2.tex", "R22_orig19_NIR.out",
                                              "optical_wes_R22_for19fromR16.dat")}, args.fetch)
    prepare(args.raw, {"Hoyt.pdf": TIP_SOURCES["Hoyt.pdf"]}, args.fetch)
    download(args.raw, args.fetch, pins)
    seen, logs = set(), []
    for name, function in (("hst_ir", ir), ("hst_optical", optical_log), ("jwst", jwst)):
        rows, products = function(args.raw, args.fetch, pins)
        require(not seen.intersection(products), "repeated products")
        seen.update(products)
        evidence("mast_" + name + ".csv", rows, args.out)
        logs.append(rows)
        print(f"{name}: {len(rows)} groups, {len(products)} pinned products")
    require(seen == set(pins), "unused detector files")
    recheck(args.raw, *logs, args.out, headers)


if __name__ == "__main__":
    main()
