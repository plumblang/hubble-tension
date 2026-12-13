"""Audit GO 1995 mosaic photometry, Figure 4 selections and conditional artificial-star recovery."""

import argparse
from contextlib import ExitStack
import csv
from pathlib import Path

import numpy as np

import cepheids
from edges import in_ellipse
from injections import experiment
from inputs import HERE, HOSTS, evidence, prepare, require, unique, verify
import journal_masks
import manual_masks
from mosaic_data import check_flux, read_plane, sources
from mosaic_photometry import detect, outside, photometry, quality, summary
from tips import ANCHORS, read_masks


def survey(sw, lw, peaks, row, disk, fig, stars, dump):
    sky = sw.wcs.all_pix2world(peaks.center, 0)
    cuts = {(False, 0): outside(sky, row, disk)}
    if row["halo_arcmin"] == "N/A":
        for m in (-1, 1):
            cuts[False, m] = outside(sky, row, disk, m)
    for m in (0, -1, 1):
        cuts[True, m] = outside(sky, row, fig, m)
    union = np.logical_or.reduce(list(cuts.values()))
    short = photometry(sw, peaks.center[union])
    long = photometry(lw, lw.wcs.all_world2pix(sky[union], 0))
    records = []
    for (journal, margin), spatial in cuts.items():
        subset = spatial[union]
        records.extend(summary(peaks, spatial, short[:, subset], long[:, subset], row, dump, margin, journal))
    f = cuts[True, 0][union]
    t = cuts[False, 0][union]
    m, c = short[1]-.86*float(row["E_BV"]), short[1]-long[1]
    good = in_ellipse(m, c, row)[0] & quality(short, long)
    require(np.sum(good & t) == records[0]["ellipse"] and
            np.sum(good & f) == next(r["ellipse"] for r in records if r["region"] == "journal"),
            "source selection accounting")
    # Positions can enter either mask without providing usable pixels in both filters.
    coords = np.array([(s.ra, s.dec) for s in stars])
    covered = np.isfinite(photometry(sw, sw.wcs.all_world2pix(coords, 0))[1])
    covered &= np.isfinite(photometry(lw, lw.wcs.all_world2pix(coords, 0))[1])
    table = outside(coords, row, disk)
    figure = outside(coords, row, fig)
    overlap = dict(field=row["field"], table_only=np.sum(good & t & ~f), both=np.sum(good & t & f),
                   journal_only=np.sum(good & ~t & f), R22=len(stars), positive=covered.sum(),
                   table_positive=np.sum(covered & table), journal_positive=np.sum(covered & figure),
                   both_positive=np.sum(covered & table & figure))
    return records, overlap


def contrasts(rows, tips):
    """Fixed estimator and weights. Keep the two region reconstructions separate."""
    path = HERE / "cepheid_fits.csv"
    verify(path, "fdbeb4f250fba270043c8e77bc679370bad2f05583435b51266dbd9d6e630be2")
    with path.open() as stream:
        ceph = unique((r["host"], float(r["N4258"])-29.398) for r in csv.DictReader(stream))
    data = []
    for journal in (False, True):
        sample = unique((r["field"], r) for r in rows if r["mode"] == "nominal" and
                        r["region"] in (("journal",) if journal else ("all", "published_radius", "digitized")))
        require(sample.keys() == tips.keys(), "missing nominal sample")

        def standard(h, measured):
            r = sample[h] if measured else tips[h]
            m, c = ("mag", "c") if measured else ("m115", "colour")
            return float(r[m])+.863*(float(r[c])+.042*(tips[h]["LW"] == "F444W"))

        def differences(h):
            w = [float(tips[a]["s_tip"])**-2 for a in ANCHORS]
            return [standard(h, b)-np.average([standard(a, b) for a in ANCHORS], weights=w) for b in (False, True)]

        for h in HOSTS:
            tab, img = differences(h)
            data.append(dict(host=h, region=sample[h]["region"], C_rel=f"{ceph[h]:.6f}",
                             T_rel_centroids=f"{tab:.6f}", T_rel_mosaics=f"{img:.6f}",
                             change_T=f"{img-tab:.6f}", d_mosaics=f"{ceph[h]-img:.6f}",
                             n=sample[h]["ellipse"], boundary=sample[h]["boundary"]))
    return data


def run(raw, fetch, out):
    if out:
        out.mkdir(parents=True, exist_ok=True)
    field, tips = sources(raw, fetch)
    names = ("table2.tex", "optical_wes_R22_for19fromR16.dat", "R22_orig19_NIR.out")
    prepare(raw, {k: cepheids.SOURCES[k] for k in names}, fetch)
    stars = cepheids.release_rows(raw)[0]
    journal, registrations, ellipses = journal_masks.recover(raw, fetch)
    manual, arcs = manual_masks.recover(raw)
    masks = read_masks(raw)
    masks.update(manual)
    evidence("manual_regions.csv", arcs, out)
    evidence("photo_registrations.csv", registrations, out)
    evidence("disk_outlines.csv", ellipses, out)
    flux, edges, checks, trials, references = [], [], [], [], []
    with ExitStack() as stack:
        def export(name, columns):
            if out:
                fh = stack.enter_context((out / name).open("x", newline=""))
                writer = csv.writer(fh, lineterminator="\n")
                writer.writerow(columns.split())
                return writer
            return None

        catalog = export("ellipse_positions.csv", "field region x0 y0 m115 mLW m115_small mLW_small")
        results = export("injected_positions.csv", "field region mode id x0 y0 peak kept ellipse m115_0 colour")
        for h, row in tips.items():
            disk = masks["N4258-Halo" if h in ANCHORS else h]
            sw, lw = (read_plane(raw, field[h][k]) for k in ("SW_product", "LW_product"))
            flux.extend(check_flux(image, h) for image in (sw, lw))
            peaks, bg = detect(sw)
            rows, counts = survey(sw, lw, peaks, row, disk, journal[h], stars[h.split("-")[0]], catalog)
            print(f"{h} in ellipse, first mask only / shared / journal only: "
                  f"{counts['table_only']}/{counts['both']}/{counts['journal_only']} vs {row['n_fit']} published",
                  flush=True)
            edges.extend(rows)
            checks.append(counts)
            seed = 1995+int(field[h]["observation"])
            for region, overlay in ((rows[0]["region"], disk), ("journal", journal[h])):
                injected, refs = experiment(sw, lw, row, overlay, bg, seed, region, dump=results)
                trials.extend(injected)
                if region != "journal":
                    for band, ids in refs:
                        references.append(dict(field=h, band=band, n=len(ids), labels="+".join(map(str, ids))))
            del sw, lw, peaks, bg
    evidence("mosaic_flux.csv", flux, out)
    evidence("mosaic_edges.csv", edges, out)
    evidence("mask_overlap.csv", checks, out)
    evidence("mosaic_distances.csv", contrasts(edges, tips), out)
    evidence("injections.csv", trials, out)
    evidence("psf_labels.csv", references, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--fetch", action="store_true", help="retrieve ~3.5 GB of listed images and catalogues")
    parser.add_argument("--out", type=Path, help="export tables and individual measurements to a fresh directory")
    args = parser.parse_args()
    run(args.raw, args.fetch, args.out)


if __name__ == "__main__":
    main()
