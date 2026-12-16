"""Measure the coverage of released Cepheids, leaving survey recovery unidentified."""

import argparse
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path

import numpy as np

from cepheids import SOURCES, Star, candidates, hoffmann, lines
from inputs import evidence, page, prepare, require, unique
from survey_frames import FIELDS, OPTICAL, frames, inventory

CATALOGUES = ("R22.pdf", "table2.tex", "table2.README", "optical_wes_R22_for19fromR16.dat",
              "h16_t1.txt", "h16_t5.txt", "H16_t6.txt")
EXPECTED = (28, 18, 22, 54, 251, 21, 33, 16, 33, 9, 30)


def catalogue(raw):
    table = (raw / "table2.tex").read_text().splitlines()
    records = [tuple(s.strip() for s in line.split("&")) for line in table[8:2158]]
    fitted = unique(((r[0], r[3]), (i, r)) for i, r in enumerate(records) if r[0] in FIELDS)
    optical = unique(((r[0], r[3]), (i, r)) for i, line in lines(raw / CATALOGUES[3])
                     if (r := line.split()) and r[0] in FIELDS)
    for k in fitted.keys() & optical.keys():
        a, b = fitted[k][1], optical[k][1]
        require(all(Decimal(a[i]) == Decimal(b[i]) for i in (1, 2, 4, 5, 6)), f"optical join {k}")
    require((len(fitted), len(optical), len(fitted.keys() & optical.keys())) == (515, 92, 87),
            "R22 table counts")
    old = hoffmann(raw, FIELDS)
    rows, positions = {}, {}
    for host, number in zip(FIELDS, EXPECTED, strict=True):
        keys = [k for k in fitted if k[0] == host]
        require(len(keys) == number, f"R22 fit membership {host}")
        keys.extend(k for k in optical if k[0] == host and k not in fitted)
        sources = [fitted[k][1] if k in fitted else optical[k][1] for k in keys]
        stars = [Star(i, r[3], float(r[1]), float(r[2]), float(r[4]), float(r[5]))
                 for i, r in enumerate(sources)]
        positions[host] = np.array([(s.ra, s.dec) for s in stars])
        prev = old[host]
        same, near, matched, *_ = candidates(stars, prev)
        require(not np.any(matched.sum(0) > 1) and not np.any(matched.sum(1) > 1),
                f"ambiguous earlier period links {host}")
        rows[host] = []
        for i, k in enumerate(keys):
            def refs(matches):
                return "+".join(str(prev[j].line) for j in np.flatnonzero(matches[i]))
            rows[host].append(dict(host=host, id=k[1], equation0=fitted[k][0] if k in fitted else "",
                                   optical_line=optical[k][0] if k in optical else "",
                                   h16_same_id=refs(same), h16_near=refs(near), h16_near_period=refs(matched)))
    return rows, positions, old


def tables(raw):
    def extract(n, columns):
        return unique((r[0], r[columns]) for line in page(raw / "R22.pdf", n).splitlines()
                      if (r := line.split()) and r[0] in FIELDS)

    obs, counts = extract(8, slice(-5, None)), extract(22, slice(1, 4))
    require(set(obs) == set(counts) == set(FIELDS), "R22 host tables")
    periods = unique((r[0], r[1]) for _, line in lines(raw / "H16_t6.txt")
                     if (r := line.split()) and r[0] in FIELDS)
    dates = defaultdict(Counter)
    for _, line in lines(raw / "h16_t1.txt"):
        host = line[:9].strip()
        if host in FIELDS:
            key = (host, int(line[10:15]), "-".join(line[22:32].split()))
            for band, start in zip(("F555W", "F814W", "F350LP"), (33, 38, 43), strict=True):
                dates[key][band] += int(line[start:start+4].strip() or 0)
    return obs, counts, periods, dates


def count_subsets(times, printed):
    # Count omitted sets, retaining the empty omission. The strict 1 s tolerance
    # allows both rounding and truncation of the published integer total.
    remaining = sum(times) - printed
    states = Counter({Decimal(0): 1})
    for t in times:
        require(t > 0, "nonpositive integration")
        states.update({v+t: n for v, n in states.items() if v+t < remaining+1})
    return sum(n for v, n in states.items() if abs(v-remaining) < 1)


def visits(ir, optical, nir, uvis, first):
    by_visit = defaultdict(lambda: [Decimal(0), Decimal(0)])
    for i, group in enumerate((ir, optical)):
        for f in group:
            by_visit[f.visit][i] += f.time
    excess = [sum(t[i] for t in by_visit.values()) - v for i, v in enumerate((nir, uvis))]
    possible = [v for v, t in by_visit.items() if all(t[i] < excess[i]+1 for i in (0, 1))]
    solutions = []
    for n in range(len(possible)+1):
        for omit in combinations(possible, n):
            if all(abs(sum(by_visit[v][i] for v in omit)-excess[i]) < 1 for i in (0, 1)):
                date = min(f.day for f in ir if f.visit not in omit)
                solutions.append(("+".join(omit) or "none", date == first))
    return solutions


def timings(host, info, main, previous):
    nir, uvis, total, proposal, first = info
    ir, opt = [[e for e in main if (e.band == "F160W") == test] for test in (True, False)]
    require({e.proposal for e in main} == {int(proposal)} | ({15640} if host == "N5643" else set()),
            f"programs {host}")
    solutions = visits(ir, opt, int(nir), int(uvis), first)
    visits_ir = defaultdict(Decimal)
    for e in ir:
        visits_ir[e.visit] += e.time
    proper = [s for s, ok in solutions if ok]
    return dict(host=host, table1_nir=nir, table1_uvis=uvis, table1_all_optical=total,
                table1_first=first, archive_first=min(e.day for e in ir),
                ir_roots=len(ir), ir_seconds=f"{sum(e.time for e in ir):.6f}",
                uvis_roots=len(opt), uvis_seconds=f"{sum(e.time for e in opt):.0f}",
                ir_subsets=count_subsets([e.time for e in ir], int(nir)),
                uvis_subsets=count_subsets([e.time for e in opt], int(uvis)),
                ir_whole_visits=count_subsets(list(visits_ir.values()), int(nir)),
                joint_whole_visits=len(solutions), joint_with_date=len(proper),
                omitted_visits_with_date="|".join(proper),
                h16_programs="+".join(map(str, sorted({k[1] for k in previous if k[0] == host}))))
def coverage(links, main):
    for band in ("F160W", *OPTICAL):
        group = [e for e in main if e.band == band]
        d = np.array([e.margins for e in group])
        require(group and d.shape[1] == len(links), f"empty filter or wrong axis {band}")
        for i, row in enumerate(links):
            row[band] = int(sum(d[:, i] >= 0))
            row[band+"_inset"] = int(sum(d[:, i] > .5))
            if row["equation0"] != "":
                require(row[band+"_inset"] > 0, f"uncovered equation {row['equation0']} {band}")
        if band == "F160W":
            for i, row in enumerate(links):
                ok = [e.sensitivity for e in group if e.margins[i] >= 0]
                row["min_photflam"] = str(min(ok)) if ok else ""
                row["max_photflam"] = str(max(ok)) if ok else ""


def summarize(raw, data, old, exposures):
    obs, counts, periods, earlier = tables(raw)
    times, samples, logs, special = [], [], [], []
    observed = defaultdict(Counter)
    for host in FIELDS:
        fov, measured, fitted = map(int, counts[host])
        rows = data[host]
        require(fov >= measured >= fitted == sum(x["equation0"] != "" for x in rows),
                f"R22 selection counts {host}")
        main = [x for x in exposures.values() if x.host == host and x.proposal != 12582]
        coverage(rows, main)
        times.append(timings(host, obs[host], main, earlier))
        samples.append(dict(host=host, fov=fov, measured=measured, fitted=fitted, before_clip=fov-measured,
                            clipped=measured-fitted, optical=sum(bool(x["optical_line"]) for x in rows),
                            optical_extra=len(rows)-fitted, h16=len(old[host]), h16_min_days=periods.get(host, ""),
                            fitted_near_period=sum(bool(x["h16_near_period"]) for x in rows[:fitted]),
                            ir_min=min(x["F160W"] for x in rows[:fitted]),
                            ir_min_inset=min(x["F160W_inset"] for x in rows[:fitted])))
        if host == "N3583":
            j, = [i for i, row in enumerate(rows) if row["id"] == "116711" and row["equation0"] == 1177]
            for band in ("F160W", *OPTICAL):
                group = [e for e in main if e.band == band]
                margins = [e.margins[j] for e in group]
                require(min(margins) > .5, f"edge at 1177 in {band}")
                special.append(dict(band=band, frames=len(group), dates=len({e.day for e in group}),
                                    seconds=f"{sum(e.time for e in group):.6f}",
                                    min_arcsec=f"{min(margins):.5f}", max_arcsec=f"{max(margins):.5f}"))
    for e in exposures.values():
        n = int(counts[e.host][2])
        if e.band in OPTICAL:
            observed[e.host, e.proposal, e.day][e.band] += e.time
        logs.append(dict(root=e.root, host=e.host, proposal=e.proposal, day=e.day, band=e.band, seconds=e.time,
                         flag=e.flag, photflam=e.sensitivity if e.band == "F160W" else "",
                         on_chip=int(sum(e.margins[:n] >= 0)), inset=int(sum(e.margins[:n] > .5))))
    history = []
    for key in sorted(set(earlier) | {k for k in observed if k[0] in periods}):
        host, proposal, day = key
        for band in OPTICAL:
            a, b = earlier[key][band], observed[key][band]
            if a or b:
                history.append(dict(host=host, proposal=proposal, day=day, band=band, h16_seconds=a,
                                    archive_wfc3_seconds=b if proposal in (11570, 12582, 12880) else ""))
    require([sum(s[k] for s in samples) for k in ("fov", "measured", "fitted")] == [628, 518, 515],
            "R22 denominators")
    return {"exposures": logs, "observations": times, "selection": samples, "optical": history,
            "membership": [row for host in FIELDS for row in data[host]], "star1177": special}


def run(raw, fetch=False, check_inventory=False, out=None):
    prepare(raw, {k: SOURCES[k] for k in CATALOGUES}, fetch)
    data, positions, old = catalogue(raw)
    exposures = frames(raw, fetch, positions)
    if check_inventory:
        inventory(raw, fetch, exposures)
    results = summarize(raw, data, old, exposures)
    if out is not None:
        (out / "survey").mkdir(parents=True)
    for name, rows in results.items():
        evidence("survey/"+name+".csv", rows, out)
    print("Verified 746 WFC3 exposures, 515 fitted rows and five additional optical IDs.")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--inventory", action="store_true", help="also compare current MAST associations")
    parser.add_argument("--out", type=Path, help="write a new comparison directory instead of matching CSVs")
    args = parser.parse_args()
    run(args.raw, args.fetch, args.inventory, args.out)
