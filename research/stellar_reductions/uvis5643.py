"""Recheck the N5643 stellar catalogue with the optical visits underlying R22."""

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np

from inputs import evidence, require
from uvis_blends import overlaps
from uvis_data import BANDS, calibration, catalogues, download, visits
from uvis_flux import infrared, optical
from uvis_periods import scan
from uvis_positions import localize, search_rates, tie, withhold

METHODS = ("rate12", "rate08", "rate16", "rate12_median")


def formatted(rows):
    def value(key, x):
        if not isinstance(x, (float, np.floating)):
            return x
        if not np.isfinite(x):
            return ""
        if key == "photflam":
            return f"{x:.8g}"
        return f"{x:.8f}" if key in {"t", "ra", "dec", "p_fits"} else f"{x:.6f}"
    return [{k: value(k, x) for k, x in row.items()} for row in rows]


def rates(raw, calib, stars, exposures, coords, valid):
    fluxes = {k: np.full((len(stars), len(exposures)), np.nan) for k in METHODS}
    details = []
    idx, = np.where(valid)
    for j, v in enumerate(exposures):
        r = optical(raw, v, coords[valid], calib)
        for k in METHODS:
            fluxes[k][valid, j] = r[k]
        details.extend(dict(product=v.name, equation0=stars[i].index, **{k: col[z] for k, col in r.items()})
                       for z, i in enumerate(idx))
    return fluxes, details


def colours(matrix, bands, cal, stars):
    result = []
    for band in BANDS[1:]:
        data = matrix[:, bands == band]
        valid = np.isfinite(data)
        n = valid.sum(1)
        mean = np.nansum(data, axis=1)/np.where(n > 0, n, np.nan)
        use = (n >= 2) & (mean > 0)
        result.append((n, mean, np.where(use, cal[band, 1][0]-2.5*np.log10(np.where(use, mean, 1)), np.nan)))
    (nv, v, mv), (ni, i, mi) = result
    color = mv-mi
    release = np.array([s.vi for s in stars])
    ok = np.isfinite(color)
    require(ok.any(), "no colour measurements")
    diff = color[ok]-release[ok]
    return dict(n555=nv, n814=ni, f555=v, f814=i, vi=color), dict(
        n_color=ok.sum(), nonpositive_V=((nv >= 2) & (v <= 0)).sum(), nonpositive_I=((ni >= 2) & (i <= 0)).sum(),
        diff16=np.quantile(diff, .16), diff50=np.median(diff), diff84=np.quantile(diff, .84),
        at_386=-.386*np.median(diff))


def compare_ir(stars, fluxes):
    records, report = defaultdict(dict), []
    for rad in (.13, .26):
        rows = [r for r in fluxes if r["radius"] == rad]
        matched = defaultdict(list)
        labels = ("refined", "common", "reflected", "raw")
        for r in rows:
            ratio = np.array([r[k] for k in labels])/r["q"]
            if np.isfinite(ratio).all():
                matched[r["equation0"]].append(ratio)
        stats = []
        for s in stars:
            rates = matched.get(s.index, ())
            summary = np.median(rates, axis=0) if rates else np.full(len(labels), np.nan)
            if rates:
                stats.append(summary)
            tag = f"ir{round(rad*100)}_"
            records[s.index][tag+"n"] = len(rates)
            records[s.index].update({tag+k: v for k, v in zip(labels, summary, strict=True)})
        require(stats, f"no joint F160W measurements at {rad}")
        data = np.array(stats)
        delta = data[:, 0]-data[:, 1]
        entry = dict(arcsec=rad, matched=len(data), epochs=sum(map(len, matched.values())),
                     p16=np.quantile(delta, .16), p50=np.median(delta), p84=np.quantile(delta, .84),
                     positive_delta=(delta > 0).sum())
        for label, rate in zip(labels, data.T, strict=True):
            entry[label] = np.median(rate)
            entry[label+"_nonpos"] = (rate <= 0).sum()
        report.append(entry)
    return records, report


def recheck(raw, fetch, out):
    parents = visits(raw, fetch)
    download(raw, fetch, parents)
    stars, period, redshift, references = catalogues(raw, fetch)
    calib = calibration(raw, fetch)
    refs = withhold(stars, references)
    exposures, center, diagnostic = tie(raw, stars, refs, parents, calib)
    bands = np.array([v.band for v in exposures])
    white = [v for v in exposures if v.band == "F350LP"]
    require([sum(bands == k) for k in BANDS] == [16, 3, 4], "N5643 cadence")
    samples = np.stack([search_rates(raw, v, center) for v in white[:10]])
    positions, valid, offsets = localize(samples, center)
    diagnostic.update(localized=valid.sum(), edge=(valid & ((abs(offsets[:, 0]) == .16)
                      | (abs(offsets[:, 1]) == .20))).sum(), zHEL=redshift)
    print("UVIS tie", formatted([diagnostic])[0], flush=True)
    flux, detail = rates(raw, calib, stars, exposures, positions, valid)
    ir_ties, infrared_rates = infrared(raw, fetch, stars, refs, positions, center, valid)
    ir, summary = compare_ir(stars, infrared_rates)
    print("F160W matched medians", formatted(summary), flush=True)
    times = np.array([v.meta["t"] for v in white])
    series = {key: value[:, bands == "F350LP"] for key, value in flux.items()}
    blends = overlaps(raw, calib, white, stars, samples, times-times[0], period*(1+redshift),
                      center, positions, valid, series)
    records, reports, color_stats = [], [], []
    for k in METHODS:
        analysis, stats, profile = scan(times, series[k], period, redshift, k, k == "rate12")
        reports.extend(stats)
        color, color_summary = colours(flux[k], bands, calib, stars)
        color_stats.append(dict(estimator=k, **color_summary))
        if k != "rate12":
            continue
        if out:
            evidence("uvis_phase_grid.csv", formatted(profile), out)
        print("Primary aperture", formatted([stats[0]])[0], flush=True)
        for j, s in enumerate(stars):
            records.append(dict(equation0=s.index, id=s.name, located=int(valid[j]),
                                ra=positions[j, 0], dec=positions[j, 1],
                                east=offsets[j, 0] if valid[j] else np.nan,
                                north=offsets[j, 1] if valid[j] else np.nan, span=offsets[j, 2],
                                p_print=s.period, p_fits=period[j], p_hel=period[j]*(1+redshift),
                                **analysis[j], vi_r22=s.vi, **{name: v[j] for name, v in color.items()}, **ir[s.index]))
    require(len(records) == 251, "lost N5643 catalogue rows")
    for filename, rows in (("visits", [v.meta for v in exposures]), ("tie", [diagnostic]), ("stars", records),
                           ("periods", reports), ("colours", color_stats), ("infrared", summary),
                           ("overlap", blends)):
        evidence(f"uvis_{filename}.csv", formatted(rows), out)
    if out:
        for filename, rows in (("optical_epochs", detail), ("infrared_epochs", infrared_rates),
                               ("infrared_ties", ir_ties)):
            evidence(f"uvis_{filename}.csv", formatted(rows), out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    recheck(args.raw, args.fetch, args.out)


if __name__ == "__main__":
    main()
