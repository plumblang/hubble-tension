"""Purely geometric coverage diagnostics at the released SH0ES positions."""

from collections import defaultdict
import csv
from math import cos, radians

from astropy.wcs import WCS
from astropy.wcs.utils import proj_plane_pixel_scales
import numpy as np

from cepheids import release_rows
from edges import ell_radius
from inputs import ANCHOR, HERE, evidence, require
from tips import read_masks


def inside(h, sky, key=" ", *, distortion=None):
    require(h["CTYPE1" + key.strip()] == "RA---TAN-SIP" and
            ("CPDIS1" not in h or distortion is not None), "unexpected WCS")
    w = WCS(h, key=key, fix=False, fobj=distortion)
    scale = proj_plane_pixel_scales(w)*3600
    size = np.array([h["NAXIS1"], h["NAXIS2"]])
    # Do not extrapolate distortion polynomials far outside a chip.
    delta = (sky - w.wcs.crval)*[cos(radians(w.wcs.crval[1])), 1]*3600
    close = np.linalg.norm(delta, axis=1) < 1.5*np.linalg.norm(scale*size)
    answer = np.full(len(sky), -np.inf)
    if np.any(close):
        xy = w.all_world2pix(sky[close], 0, quiet=True)
        distances = np.minimum(xy + .5, size - .5 - xy)*scale
        margin = np.min(distances, axis=1)
        valid = margin >= 0
        if np.any(valid):
            np.testing.assert_allclose(w.all_pix2world(xy[valid], 0), sky[close][valid], atol=1e-7, rtol=0)
        answer[close] = margin
    return answer


def recheck(raw, ir, optical, jwst, out, headers):
    stars = release_rows(raw)[0]
    masks = read_masks(raw)
    with (HERE / "cepheids.csv").open() as f:
        logs = {r["host"]: r for r in csv.DictReader(f)}
    positions = {key: np.array([(s.ra, s.dec) for s in group]) for key, group in stars.items()}
    ir_entries, ir_seconds = defaultdict(list), defaultdict(float)
    alternatives = defaultdict(list)
    cal = defaultdict(set)
    ir_hit, jw_hit = defaultdict(list), defaultdict(list)
    for r in ir:
        host = r["host"]
        for root in r["roots"].split("+"):
            p, h = headers(raw, root + "_flt.fits")
            cal["IR"].add((p["CAL_VER"], p["CRDS_CTX"]))
            ir_seconds[host, p["PROPOSID"]] += p["EXPTIME"]
            ir_entries[host].append((root, p["PROPOSID"], inside(h, positions[host])))
            if host == ANCHOR:
                require(h["WCSNAMEA"] == "IDC_w3m18525i", "unexpected alternate anchor WCS")
                alternatives[p["PROPOSID"] == 16198].append(inside(h, positions[host], key="A"))
    for r in optical:
        for root in r["roots"].split("+"):
            p, _ = headers(raw, root + "_flc.fits")
            cal["optical"].add((p["CAL_VER"], p["CRDS_CTX"]))
    old, new = [np.max([a for _, pid, a in ir_entries[ANCHOR] if (pid == 16198) == flag], axis=0)
                for flag in (False, True)]
    alt_old, alt_new = [np.max(alternatives[flag], axis=0) for flag in (False, True)]
    print(f"NGC 4258 outside 11570+15640: {sum(old < 0)} current, {sum(alt_old < 0)} alternate, "
          f"{sum((old < 0) & (alt_old < 0))} both")
    only_new = []
    for i in np.flatnonzero(old < 0):
        require(new[i] >= 0, f"no coverage {stars[ANCHOR][i].name}")
        roots = [root for root, pid, a in ir_entries[ANCHOR] if pid == 16198 and a[i] >= 0]
        only_new.append(dict(equation0=stars[ANCHOR][i].index, id=stars[ANCHOR][i].name,
                             old_margin_arcsec=f"{old[i]:.3f}", new_margin_arcsec=f"{new[i]:.3f}",
                             alt_old_arcsec=f"{alt_old[i]:.3f}", alt_new_arcsec=f"{alt_new[i]:.3f}",
                             roots="+".join(roots)))
    evidence("anchor_coverage.csv", only_new, out)
    records, expanded = [], []
    bounds = []
    for r in jwst:
        field = r["field"]
        host = field.split("-")[0]
        n = len(stars[host])
        corners = []
        sw, lw = np.zeros(n, int), np.zeros(n, int)
        both, inset = np.zeros(n, int), np.zeros(n, int)
        for root in r["roots"].split("+"):
            distances = defaultdict(list)
            for module in "ab":
                for chip in ("1", "2", "3", "4", "long"):
                    suffix = "nrc" + module + chip
                    p, h = headers(raw, f"{root}_{suffix}_cal.fits")
                    cal["JWST"].add((p["CAL_VER"], p["CRDS_CTX"]))
                    if chip == "long" and host == ANCHOR:
                        poly = h["S_REGION"].split()
                        require(poly[:2] == ["POLYGON", "ICRS"], "expected sky polygon")
                        corners.extend(np.array(poly[2:], float).reshape(-1, 2))
                    distances[p["FILTER"]].append(inside(h, positions[host]))
            a, b = [np.max(distances[band], axis=0) for band in ("F115W", r["LW"])]
            sw += a >= 0
            lw += b >= 0
            both += np.minimum(a, b) >= 0
            inset += np.minimum(a, b) >= 1
            for i in np.flatnonzero(np.minimum(a, b) >= 0):
                jw_hit[field, i].append(root)
        nir_all, nir_log = np.zeros(n, int), np.zeros(n, int)
        for root, proposal, margin in ir_entries[host]:
            nir_all += margin >= 0
            if proposal != 16198:
                nir_log += margin >= 0
            for i in np.flatnonzero(margin >= 0):
                if root not in ir_hit[host, i]:
                    ir_hit[host, i].append(root)
        programs = sorted(pid for h, pid in ir_seconds if h == host)
        if host == ANCHOR:
            ra, dec = np.array(corners).T
            bounds.append(dict(field=field, LW=r["LW"], min_RA=f"{min(ra):.6f}", max_RA=f"{max(ra):.6f}",
                               min_dec=f"{min(dec):.6f}", max_dec=f"{max(dec):.6f}"))
        projected = ["", ""]
        cut = masks[field][-3]
        if cut != "N/A" and field != "N4258-Halo":
            disk = masks["N4258-Halo"] if host == ANCHOR else masks[field]
            projected = [np.sum((ell_radius(positions[host], disk, alt) >= float(cut)) & (both > 0))
                         for alt in (False, True)]
        records.append(dict(field=field, stars=n, r22_s=logs[host]["r22_F160W_s"],
                            proposals="+".join(map(str, programs)),
                            FLT_s="+".join(f"{ir_seconds[host, pid]:.3f}" for pid in programs),
                            n_FLT=len(ir_entries[host]), IR_no16198=np.sum(nir_log > 0),
                            IR_all=np.sum(nir_all > 0), SW=np.sum(sw > 0), LW=np.sum(lw > 0),
                            simultaneous=np.sum(both > 0), inset_1arcsec=np.sum(inset > 0),
                            IR_and_both=np.sum((nir_all > 0) & (both > 0)),
                            outside_N=projected[0], outside_E=projected[1]))
        for i, t in enumerate(stars[host]):
            expanded.append(dict(field=field, equation0=t.index, id=t.name, IR=nir_all[i],
                                 SW=sw[i], LW=lw[i], simultaneous=both[i], inset_1arcsec=inset[i],
                                 FLT="+".join(ir_hit[host, i]), paired_JWST="+".join(jw_hit[field, i])))
    for label, versions in sorted(cal.items()):
        print(label, sorted(versions))
    for anchor in (True, False):
        rows = [r for r in expanded if r["field"].startswith(ANCHOR) == anchor and r["simultaneous"]]
        print(f"Distinct {'anchor' if anchor else 'host'} rows on both JWST bands: "
              f"{len({r['equation0'] for r in rows})}")
    evidence("footprints.csv", sorted(records, key=lambda x: x["field"]), out)
    evidence("anchor_bounds.csv", bounds, out)
    if out:
        evidence("geometric_coverage.csv", expanded, out)
