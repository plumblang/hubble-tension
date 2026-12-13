"""Audit archival F160W measurements at released Cepheid positions. No distance refit."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path

from astropy.io import fits
import numpy as np
from scipy.stats import rankdata

from cepheids import FIELDS
from inputs import evidence, prepare, require, unique
import ir_frames
from ir_photometry import records
from ir_registration import register, align
import ladder
import mosaic_data


def number(x):
    return f"{x:.6f}" if np.isfinite(x) else ""


def median(a):
    finite = a[np.isfinite(a)]
    return np.median(finite) if len(finite) else np.nan


def inferred(raw, fetch, by_host):
    prepare(raw, {ladder.C: ladder.SOURCES[ladder.C]}, fetch)
    stars = [s for h in FIELDS for s in by_host[h]]
    ids = np.array([s.index for s in stars])
    with fits.open(raw/ladder.C) as hd:
        cov = hd[0].data[np.ix_(ids, ids)].astype(float)
    require(np.array_equal(cov, cov.T), "asymmetric covariance")
    local = ladder.covariance_modes(cov, [s.host for s in stars])[1]
    largest = np.max(abs(local/.20-np.round(local/.20, 3)))
    print(f"Largest departure from a millimagnitude grid {largest:.4g} mag")
    return unique(zip(ids, local/.20, strict=True))


def assemble(raw, fetch):
    stars, visits, pam, ee, zp = ir_frames.sources(raw, fetch)
    corrections = inferred(raw, fetch, stars)
    fields = mosaic_data.sources(raw, fetch, short_only=True)[0]
    ties, stacks, alignment, data = defaultdict(list), [], [], []
    for field, info in fields.items():
        if field.endswith("-Halo"):
            continue
        h = field.split("-")[0]
        tie, row = register(raw, field, mosaic_data.read_plane(raw, info["SW_product"]), stars[h])
        ties[h].append(tie)
        stacks.append(row)
    tied = unique((star.index, (t.field, coord)) for ts in ties.values() for t in ts
                  for star, coord in zip(t.members, t.sky, strict=True))
    for name, visit in visits.items():
        h = visit["host"]
        fr = ir_frames.read(raw, name, visit, zp)
        diag, offset = align(fr, ties[h])
        rows = records(fr, pam, ee, ties[h], offset, name) if diag["status"] == "aligned" else []
        alignment.append(dict(host=h, product=name, pid=visit["proposal"], mjd=f"{fr.pri['EXPSTART']:.7f}",
                              exptime=f"{fr.pri['EXPTIME']:.4f}", photflam=f"{fr.pri['PHOTFLAM']:.8g}",
                              vega=number(fr.zp), n_center=len(rows),
                              n_valid13=sum(np.isfinite(r["f13_mean"]) for r in rows), **diag))
        data.extend(rows)
    unique(((r["equation0"], r["product"]), True) for r in data)
    return stars, corrections, tied, stacks, alignment, data


def aggregate(rows):
    def col(k):
        return np.array([r[k] for r in rows], float)
    q = col("q")
    core = col("f13_mean")/q
    controls = np.column_stack([core, *(col(k)/q for k in ("raw13", "plus13", "minus13"))])
    matching = controls[np.isfinite(controls).all(1)]
    changes = {name: median((col(name)-col("f13_mean"))/q)
               for name in ("f13_cap", "f13_med", "f26_mean", "f39_mean")}
    return dict(n=len(rows), usable=np.isfinite(core).sum(), n_control=len(matching),
                q=median(q), level=median(col("mean")), sky=median(col("mean")-col("frame_level")),
                skew=median(col("mean")-col("median")), f13_ratio=median(core),
                cap_change=changes["f13_cap"], median_change=changes["f13_med"],
                f26_change=changes["f26_mean"], f39_change=changes["f39_mean"],
                control_center=median(matching[:, 0]), control_raw=median(matching[:, 1]),
                control_plus=median(matching[:, 2]), control_minus=median(matching[:, 3]))


def by_star(stars, corrections, tied, data):
    each = defaultdict(list)
    for r in data:
        each[r["equation0"]].append(r)
    result = []
    for h in FIELDS:
        for s in stars[h]:
            i = s.index
            field, sky = tied.get(i, ("", (np.nan, np.nan)))
            r = aggregate(each.get(i, ()))
            status = ("outside tie" if not field else "no aligned frame" if not r["n"] else
                      "no good aperture" if not r["usable"] else "measured")
            corr = corrections[i]
            result.append(dict(host=h, id=s.name, equation0=i, field=field, state=status,
                               ra=f"{sky[0]:.8f}" if field else "", dec=f"{sky[1]:.8f}" if field else "",
                               H=f"{s.h_mag:.2f}", inferred_mag=corr, inferred_rate=r["q"]*np.expm1(.4*np.log(10)*corr),
                               **r))
    require(len(result) == 1357 and set(each) <= set(tied), "untraced Cepheid")
    return result


def rho(a, b, control=None):
    x, y = rankdata(a), rankdata(b)
    if control is not None:
        z = np.column_stack((np.ones(len(x)), rankdata(control)))
        x = x-z@np.linalg.lstsq(z, x, rcond=None)[0]
        y = y-z@np.linalg.lstsq(z, y, rcond=None)[0]
    return np.corrcoef(x, y)[0, 1]


def summary(stars):
    output = []
    for h in FIELDS:
        all_rows = [r for r in stars if r["host"] == h]
        use = [r for r in all_rows if r["usable"]]
        require(len(use) >= 3, f"insufficient matched stars {h}")

        def col(key):
            return np.array([r[key] for r in use])

        rate, level, sky, skew, q = map(col, ("inferred_rate", "level", "sky", "skew", "q"))
        core = col("f13_ratio")
        ctrl = col("n_control") > 0
        low = np.argsort(sky, kind="stable")[:len(use)//3]
        output.append(dict(host=h, total=len(all_rows), tied=sum(bool(r["field"]) for r in all_rows),
                           measured=len(use), exposures=col("usable").sum(), nonpositive=(core <= 0).sum(),
                           p16=np.quantile(core, .16), p50=median(core), p84=np.quantile(core, .84),
                           n_low=len(low), low_p50=median(core[low]), n_common=ctrl.sum(),
                           **{key: median(col(key)) for key in ("control_center", "control_raw", "control_plus",
                              "control_minus", "cap_change", "median_change", "f26_change", "f39_change")},
                           rho_level=rho(rate, level), rho_sky=rho(rate, sky), rho_skew=rho(rate, skew),
                           rho_level_given_q=rho(rate, level, q),
                           rho_sky_given_q=rho(rate, sky, q), rho_skew_given_q=rho(rate, skew, q)))
    return output


def rounded(rows):
    return [{k: number(x) if isinstance(x, (float, np.floating)) else x for k, x in r.items()} for r in rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    by_host, corrections, tied, stacks, alignment, data = assemble(args.raw, args.fetch)
    stars = by_star(by_host, corrections, tied, data)
    hosts = summary(stars)
    for filename, rows in (("ir_stacks", stacks), ("ir_alignment", alignment),
                           ("ir_photometry", rounded(stars)), ("ir_hosts", rounded(hosts))):
        evidence(filename+".csv", rows, args.out)
    if args.out:
        evidence("ir_exposures.csv", rounded(data), args.out)
    print("FLT registration", dict(Counter(r["status"] for r in alignment)))
    print("R22 equations", dict(Counter(r["state"] for r in stars)))
    print(f"{len(data)} projected apertures, {sum(r['usable'] for r in stars)} usable at 0.13 arcsec")


if __name__ == "__main__":
    main()
