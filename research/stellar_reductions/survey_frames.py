"""Verify the WFC3 exposures in the eleven-host development fields."""

from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from astropy.io import fits
import numpy as np

import archive
from footprints import inside
from inputs import HERE, require, unique, verify


PINS = "71fe1f199464551e9ef69348eb6c920f3862592421c0639eca238bcf8863f03b"
FIELDS = ("N0691", "N1015", "N2608", "N3583", "N5643", "N7250", "N7541", "N7678", "U9391", "N4424", "N4639")
OPTICAL = ("F350LP", "F555W", "F814W")
ALIAS = "hst_12880_03_wfc3_uvis_f555w_ic1303e9_flc.fits"
ORIGINAL = "ic1303e9q_flc.fits"
SECOND = "84000000-84115199"
FULL, SUB = "168000000-", "42000000-"


def field(target):
    return "N4424" if target == "SN2012CG" else target.replace("NGC-", "N").removesuffix("-UVIS")


def pins():
    path = HERE / "survey/ranges.csv"
    verify(path, PINS)
    with path.open() as stream:
        names = csv.reader(stream)
        require(next(names) == ["product", "prefix_sha256", "second_sha256", "distortion_sha256"],
                "range columns")
        records = unique((f, (p, m, e)) for f, p, m, e in names)
    require(len(records) == 747 and {ALIAS, ORIGINAL} <= records.keys(), "exposure count")
    for name, (prefix, mid, end) in records.items():
        require(name == ALIAS or re.fullmatch(r"i[a-z0-9]{8}_fl[ct]\.fits", name), name)
        require(bool(end) == (name.endswith("_flc.fits") and name != ALIAS)
                and (not mid or end), f"wrong WCS pieces {name}")
        for digest in (prefix, mid, end):
            require(not digest or re.fullmatch("[0-9a-f]{64}", digest), name)
    return records


def ranges(raw, fetch, records):
    archive.download(raw, fetch, {name: value[0] for name, value in records.items()})
    target = raw / "wcs"
    if fetch:
        target.mkdir(exist_ok=True)

    def get(item):
        name, span, digest = item
        path = target / f"{name}.{span}"
        if fetch and not path.exists():
            with NamedTemporaryFile(dir=target) as tmp:
                subprocess.run(["curl", "-fsSL", "--proto", "=https", "--max-time", "60", "--retry", "2",
                                "--max-filesize", "2100000", "--range", span, archive.url(name)],
                               stdout=tmp, check=True, timeout=190)
                tmp.flush()
                verify(Path(tmp.name), digest)
                path.hardlink_to(tmp.name)
        verify(path, digest)

    pieces = [(f, span, key) for f, (_, m, e) in records.items()
              for span, key in [(SECOND, m), (FULL if m else SUB, e)] if key]
    require(len(pieces) == 1118, "WCS range count")
    with ThreadPoolExecutor(3) as pool:
        for i, _ in enumerate(pool.map(get, pieces), 1):
            if i % 200 == 0:
                print(f"{i}/{len(pieces)} WCS ranges verified", flush=True)


def read_piece(raw, name, span):
    start = int(span.split("-")[0])
    part = (raw / "wcs" / f"{name}.{span}").read_bytes()
    offset = part.index(b"XTENSION=")
    require((start + offset) % 2880 == 0, f"unaligned FITS extension {name}")
    return part[offset:]


def uvis(raw, name, subarray, first, positions):
    chips = [first]
    if not subarray:
        chips.append(fits.Header.fromstring(read_piece(raw, name, SECOND)))
    tail = read_piece(raw, name, SUB if subarray else FULL)
    prefix = fits.PrimaryHDU().header.tostring().encode("ascii")
    with fits.HDUList.fromstring(prefix + tail) as hd:
        uses_lookup = first.get("CPDIS1") == "LOOKUP"
        for label in ("WCSDVARR", "D2IMARR"):
            require(sorted(x.ver for x in hd if x.name == label)
                    == list(range(1, 2 * len(chips) + 1)) * int(uses_lookup), f"{label} {name}")
        margins = []
        for j, h in enumerate(chips):
            require((h["EXTNAME"], h["EXTVER"], h["CCDCHIP"]) == ("SCI", j + 1, len(chips) - j)
                    and all(h.get(k) == ("LOOKUP" if uses_lookup else None)
                            for k in ("CPDIS1", "CPDIS2", "D2IMDIS1", "D2IMDIS2")), f"chip {name}")
            margins.append(inside(h, positions, distortion=hd))
    return np.max(margins, axis=0)


@dataclass(frozen=True)
class Exposure:
    root: str
    host: str
    proposal: int
    day: str
    band: str
    time: Decimal
    flag: str
    sensitivity: Decimal
    margins: np.ndarray

    @property
    def visit(self):
        return self.root[:6]

    @property
    def parent(self):
        camera = "ir" if self.band == "F160W" else "uvis"
        return f"hst_{self.proposal}_{self.visit[4:]}_wfc3_{camera}_{self.band.lower()}_{self.visit}"


def frames(raw, fetch, coordinates):
    records = pins()
    ranges(raw, fetch, records)
    p, _ = archive.headers(raw, ORIGINAL)
    alias, _ = archive.headers(raw, ALIAS)
    keys = "ROOTNAME TARGNAME PROPOSID FILTER DATE-OBS EXPSTART EXPTIME DETECTOR".split()
    require(all(alias[k] == p[k] for k in keys) and p["EXPTIME"] == 480, "HAP exposure identity")
    answer = {}
    for name in records:
        if name == ALIAS:
            continue
        p, x = archive.headers(raw, name)
        host = field(p["TARGNAME"])
        band = p["FILTER"]
        ir = band == "F160W"
        root = p["ROOTNAME"]
        require(p["INSTRUME"] == "WFC3" and p["DETECTOR"] == ("IR" if ir else "UVIS")
                and (ir or band in OPTICAL) and host in FIELDS and root not in answer
                and name == root + ("_flt.fits" if ir else "_flc.fits")
                and (p["PROPOSID"] == 12582) == (p["TARGNAME"] == "SN2012CG") == p["SUBARRAY"],
                f"product identity {name}")
        pos = coordinates[host]
        d = inside(x, pos) if ir else uvis(raw, name, p["SUBARRAY"], x, pos)
        require((np.isfinite(d) | (p["SUBARRAY"] & np.isneginf(d))).all() and p["PHOTFLAM"] > 0 and p["EXPTIME"] > 0, name)
        answer[root] = Exposure(root, host, p["PROPOSID"], p["DATE-OBS"], band, Decimal(str(p["EXPTIME"])),
                                p["EXPFLAG"], Decimal(str(p["PHOTFLAM"])), d)
    require(Counter((f.band == "F160W", f.proposal == 12582) for f in answer.values()) ==
            {(True, False): 178, (False, False): 556, (False, True): 6, (True, True): 6}, "wrong exposure inventory")
    return answer


def inventory(raw, fetch, exposures):
    """Optional comparison to a mutable catalogue, separate from replay of pinned bytes."""
    programs = sorted({str(x.proposal) for x in exposures.values()})
    data = archive.query(raw, fetch, "survey_hst", "Caom.Filtered", columns=archive.CAOM,
                         filters=archive.filters(obs_collection=["HST"], proposal_id=programs,
                                                 filters=["F160W", *OPTICAL]))
    groups = unique((r["obs_id"], r) for r in data if r["obs_id"].startswith("hst_")
                    and field(r["target_name"]) in FIELDS and r["instrument_name"].startswith("WFC3/"))
    require(set(groups) == {v.parent for v in exposures.values()} and len(groups) == 319, "MAST groups")
    parents = unique((r["obsid"], r) for r in groups.values())
    ids = sorted(map(str, parents))
    members = defaultdict(list)
    for i in range(0, len(ids), 60):
        rows = archive.query(raw, fetch, f"survey_products_{i}", "Caom.Products",
                             obsid=",".join(ids[i:i + 60]))
        for r in rows:
            name = r["productFilename"]
            suffix = "_flt.fits" if parents[r["parent_obsid"]]["instrument_name"] == "WFC3/IR" else "_flc.fits"
            if not ((r["project"] == "CALWF3" and name.endswith(suffix))
                    or (r["project"] == "HAP-SVM" and name == ALIAS)):
                continue
            require(r["dataRights"] == "PUBLIC" and r["dataURI"] == "mast:HST/product/" + name, name)
            members[r["parent_obsid"]].append(ORIGINAL if name == ALIAS else name)
    seen = []
    for key, r in groups.items():
        names = members.pop(r["obsid"])
        total = Decimal(0)
        for name in names:
            e = exposures[name[:9]]
            require(e.parent == key and e.host == field(r["target_name"])
                    and e.band == r["filters"] and str(e.proposal) == r["proposal_id"]
                    and name == e.root + ("_flt.fits" if e.band == "F160W" else "_flc.fits"), name)
            total += e.time
            seen.append(e.root)
        require(abs(total - Decimal(str(r["t_exptime"]))) < Decimal(".001"), key)
    require(not members and sorted(seen) == sorted(exposures), "missing or repeated exposure")
