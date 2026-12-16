"""Trace the target equations in the released SH0ES catalogue to earlier optical data."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from math import ceil

import numpy as np
from astropy.time import Time
from astropy.timeseries import LombScargle

from inputs import ANCHOR, ARXIV, HOSTS, evidence, page, require, unique

RELEASE = "PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/"
SHOES = "https://raw.githubusercontent.com/" + RELEASE + "SH0ES_Data/"
IOP = "https://content.cld.iop.org/journals/"
Y22 = IOP + "0004-637X/940/1/64/revision1/apjac51dbt"
H16 = IOP + "0004-637X/830/1/10/revision1/apjaa3610t"
H15 = IOP + "1538-3881/149/6/183/revision1/aj512224t"
SOURCES = {
    "R22.pdf": (ARXIV + "2112.04510v3", "572e5d2c0f32bf6e80a118eec13ed0107e1e2830f9ebe90b5bc4e9d1b7fa5df1"),
    "table2.tex": (SHOES + "table2.tex", "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4"),
    "table2.README": (SHOES + "table2.README", "3747acd166dcb77eab2e6145a17116bc04f1d7283e972ec2db0ff823bcfcb8bf"),
    "R22_orig19_NIR.out": (SHOES + "R22_orig19_NIR.out",
                          "3f2fe90d77f5899f68e836038552235604156033cc3ddb555da1c8d328d71318"),
    "optical_wes_R22_for19fromR16.dat": (SHOES + "optical_wes_R22_for19fromR16.dat",
                                         "ebe99cc20c27bbbf32791a1a55cd3bc27a0ac3e79d59d8b971b9b365617ca51e"),
    "h15_t6.txt": (H15 + "6_mrt.txt", "f384c263a854274045d96bf2b703590c9b418966f4c255e374b7b94c74288386"),
    "h15_t1.txt": (H15 + "1_ascii.txt", "a94d54916d9edaecbc7ff413f16067318e80a00b749bb8f5eb7da936e88449e6"),
    "h15_t2.txt": (H15 + "2_ascii.txt", "5031bb6f7bdbd8c001d3f1fbbc7ed0db989a94acf4dd696d9f18b73ed4b25e5d"),
    "h15_t5.txt": (H15 + "5_ascii.txt", "034e7e549b0d0ee191eb42c5e466028bf247367be28204d4f9785307f019cd99"),
    "h15_t8.txt": (H15 + "8_mrt.txt", "5da0d6a97775ab69d736578aa0295e2aa4fb94ea74f94bf202129b81d1f95d71"),
    "h16_t1.txt": (H16 + "1_mrt.txt", "0e08e6882aaefcb8029ef242494509ca4932c521dcd44845c21ee60b29ec3873"),
    "h16_t5.txt": (H16 + "5_mrt.txt", "b8b7e73aa6ac9e25840e8c07d290f37cd38bc475aa870ff73ba5657d6124872e"),
    "h16_t7.txt": (H16 + "7_mrt.txt", "91c5d16282423275638ff14001161ef4b542399767eb4187cfdd39a2de1a6461"),
    "H16_t6.txt": (H16 + "6_ascii.txt", "5b169d2922588d689deb2a81a30a88c4a605b25ac7540fb5925cf224850509da"),
    "y22_t1.txt": (Y22 + "1_mrt.txt", "bd25607c59ab7a8b7af807d35a422b5dd1c9f5f91f42d7f15dd21ce96488ec0e"),
    "y22_t2.txt": (Y22 + "2_mrt.txt", "69da346b61f08701472cd4eb8e88f6bff5b6b08eeec298f7971cb3a1c6273ee8"),
    "F15.pdf": (ARXIV + "1412.2138v2", "0129a697159c4d544614310dfa80c6c975f3d96e162b1b789c2c1548dc66a4ee"),
}
FIELDS = (*HOSTS, ANCHOR)

@dataclass(frozen=True)
class Star:
    line: int
    name: str
    ra: float
    dec: float
    period: float
    vi: float
    flag: str = ""


@dataclass(frozen=True)
class Equation(Star):
    host: str = ""
    index: int = -1
    h_mag: float = 0.
    s_w: float = 0.
    z: float = 0.


def lines(path):
    return enumerate(path.read_text().splitlines(), 1)


def release_rows(raw):
    nir, optical = [
        unique(((t[0], t[3]), (i, t)) for i, line in lines(raw / name)
               if (t := line.split()) and t[0] in FIELDS)
        for name in ("R22_orig19_NIR.out", "optical_wes_R22_for19fromR16.dat")]
    start, stop = False, False
    by_host, ids = defaultdict(list), {}
    order = []
    for line_no, line in lines(raw / "table2.tex"):
        if line.strip() == r"\startdata":
            start = True
        elif line.strip() == r"\enddata":
            stop = True
        elif start and not stop:
            t = [v.strip() for v in line.strip().rstrip("\\").split("&")]
            require(len(t) == 11, f"Table 2 field count line {line_no}")
            j = len(order)
            h, name = t[0], t[3]
            order.append(h)
            if h not in FIELDS:
                continue
            key = h, name
            require(key not in ids and t[10] == "HST", f"repeated or non-HST row {key}")
            if h != "N5643":
                require(nir[key][1] == t, f"reduced NIR file disagreement {key}")
            if key in optical:
                require(optical[key][1][:7] == t[:7], f"optical mismatch {key}")
            ids[key] = dict(equation0=j, table2_line=line_no, host=h, id=name,
                            orig19_NIR_line=nir[key][0] if key in nir else "",
                            optical_line=optical[key][0] if key in optical else "",
                            h16_id_lines="", h16_pos_P_line="", yuan_line="", earlier_id="", earlier_line="")
            by_host[h].append(Equation(line_no, name, float(t[1]), float(t[2]), float(t[4]), float(t[5]),
                                       host=h, index=j, h_mag=float(t[7]), s_w=float(t[8]), z=float(t[9])))
    require(start and stop and len(order) == 3130 and len(ids) == 1357, "SH0ES catalogue axes")
    require(set(nir) == {k for k in ids if k[0] != "N5643"}, "original-host file membership")
    return by_host, ids, list(dict.fromkeys(order)), optical


def hoffmann(raw, fields):
    h16 = defaultdict(list)
    for i, line in lines(raw / "h16_t5.txt"):
        h = line[:5].strip()
        if h in fields:
            h16[h].append(Star(i, line[26:34].strip(), float(line[6:15]), float(line[16:25]),
                               float(line[35:41]), float(line[42:48])-float(line[53:59]), line[88:90].strip()))
    return h16


def previous(raw):
    h16, yuan = hoffmann(raw, FIELDS), []
    for i, line in lines(raw / "y22_t2.txt"):
        if line.startswith("J"):
            t = line.split()
            yuan.append(Star(i, t[0], float(t[2]), float(t[3]), float(t[1]), float(t[4])-float(t[6])))
    require(len(yuan) == len({s.name for s in yuan}) == 669, "Yuan Table 2 completeness")
    return h16, yuan


def candidates(current, old):
    def array(stars, column):
        return np.array([getattr(s, column) for s in stars])
    def delta(column):
        return array(old, column) - array(current, column)[:, None]
    dx = 3600*delta("ra") * np.cos(np.radians(array(current, "dec")[:, None]))
    dy = 3600*delta("dec")
    angular = np.hypot(dx, dy)
    same = array(old, "name") == array(current, "name")[:, None]
    frac = delta("period") / array(current, "period")[:, None]
    nearby = angular <= .5
    match = nearby & (np.abs(frac) <= .02)
    return same, nearby, match, dx, dy, frac


def hst_log(raw, out):
    groups = defaultdict(list)
    for i, line in lines(raw / "y22_t1.txt"):
        if line.startswith("F") and line[1].isdigit():
            fld, epoch, date, product, band, t, dithers = line.split()
            groups[product].append((i, fld, epoch, date, band, t, dithers))
    shared = []
    for product, records in groups.items():
        if len(records) > 1:
            def joined(j):
                return "+".join(str(r[j]) for r in records)
            shared.append(dict(dataset=product, lines=joined(0), fields=joined(1),
                               dates=joined(3), filters=joined(4), exposure_s=joined(5),
                               dithers=joined(6)))
    require((sum(map(len, groups.values())), len(groups), len(shared)) == (122, 98, 24),
            "Yuan HST observation log")
    evidence("shared_datasets.csv", shared, out)


def host_table(raw, by_host, ids, optical, h16, out):
    obs = unique((t[0], t[-5:]) for line in page(raw / "R22.pdf", 8).splitlines()
                 if (t := line.split()) and t[0] in FIELDS)
    counts = unique((t[0], t[1:4]) for line in page(raw / "R22.pdf", 22).splitlines()
                    if (t := line.split()) and t[0] in FIELDS)
    pmin = unique((t[0], t[1]) for _, line in lines(raw / "H16_t6.txt")
                  if (t := line.split()) and t[0] in FIELDS)
    logs, hii = defaultdict(list), Counter()
    for _, line in lines(raw / "h16_t1.txt"):
        h = line[:9].strip().split("-")[0]
        if h in FIELDS:
            logs[h].append(line[10:15].strip())
    for _, line in lines(raw / "h16_t7.txt"):
        if line[:5].strip() in FIELDS and line[6:10].strip().startswith("H"):
            hii[line[:5].strip()] += 1
    rows = []
    for h in FIELDS:
        stars, old = by_host[h], h16[h]
        same, near, match, dx, dy, frac = candidates(stars, old)
        require(not np.any(match.sum(axis=1) > 1), f"multiple positional candidates for an equation {h}")
        dvi = []
        for i, star in enumerate(stars):
            key = ids[h, star.name]
            key["h16_id_lines"] = "+".join(str(old[j].line) for j in np.flatnonzero(same[i]))
            for j in np.flatnonzero(match[i]):
                key["h16_pos_P_line"] = old[j].line
                dvi.append(star.vi - old[j].vi)
        if h == "N4536":
            offsets = np.column_stack((dx[same], dy[same]))
            loo = [np.linalg.norm(v-np.median(np.delete(offsets, i, axis=0), axis=0))
                   for i, v in enumerate(offsets)]
            require(np.all(np.abs(frac[same]) <= .02), "N4536 period check")
            print(f"N4536 H16-R22 same-ID offset={np.median(offsets, axis=0)} arcsec. "
                  f"Max leave-one-out residual={max(loo):.6f} arcsec")
        fov, meas, fit = counts[h]
        nir, uvis, optical_s, pid, date = obs[h]
        periods = [s.period for s in stars]
        rows.append(dict(host=h, r22_F160W_s=nir, r22_UVIS_s=uvis, r22_all_opt_s=optical_s,
                         r22_NIR_PID=pid, r22_date=date, fov=fov, measured=meas, fit_print=fit,
                         fit_data=len(stars), p_min=min(periods), p_max=max(periods),
                         above_100d=sum(p > 100 for p in periods), orig19_opt_n=sum(k[0] == h for k in optical),
                         opt_same_id=sum((h, s.name) in optical for s in stars),
                         h16_log_rows=len(logs[h]), h16_PID="+".join(sorted(set(logs[h]))),
                         h16_HII_H=hii[h], h16_stars=len(old), h16_P_cut=pmin.get(h, ""),
                         h16_id=same.any(axis=1).sum(), h16_pos=near.any(axis=1).sum(),
                         h16_pos_P=match.any(axis=1).sum(), h16_id_pos_P=(same & match).sum(),
                         h16_reused=(match.sum(axis=0) > 1).sum(),
                         med_VI_diff=f"{np.median(dvi):.4f}" if dvi else ""))
    evidence("cepheids.csv", rows, out)
    return rows

def periodogram(time, band, mag, error, limit=10000):
    """The search sees no catalogue periods, aliases, phases or redshift."""
    time = time - np.min(time)
    span = np.ptp(time)
    require(span > 0 and min(error) > 0, "invalid baseline or magnitude error")
    low, high = 1/124, 1/7
    n = 1 + ceil(40 * span * (high - low))
    require(n <= limit, f"periodogram work limit: {n} frequencies")
    freq = np.linspace(low, high, n)
    power = np.zeros(n)
    ss = 0.
    for b in sorted(set(band)):
        t, y, e = (a[band == b] for a in (time, mag, error))
        require(len(np.unique(t)) > 3, "too few samples")
        ls = LombScargle(t, y, e, fit_mean=True)
        power += 2 * ls.power(freq, method="cython", normalization="psd")
        ss += np.sum(((y - np.average(y, weights=e**-2))/e)**2)
    require(np.isfinite(power).all() and ss > 0, "degenerate periodogram")
    peak = np.argmax(power)
    alternate = np.flatnonzero(abs(freq - freq[peak]) > 1/span)
    require(len(alternate) > 0, "no resolvable alternative")
    j = alternate[np.argmax(power[alternate])]
    return 1/freq[peak], 1/freq[j], power[peak]/ss, power[j]/ss, n


def shared_yuan(stars, yuan, ids):
    _, _, match, dx, dy, frac = candidates(stars, yuan)
    require(np.all(match.sum(axis=1) <= 1), "multiple Yuan candidates")
    core = [i for i, s in enumerate(stars) if s.index < 2574]
    require(len(core) == 424 and np.all(match[core].sum(axis=1) == 1) and
            np.all(match[core].sum(axis=0) <= 1), "Yuan crosswalk for equations 2150–2573")
    equations, shared = {}, []
    for i, j in zip(*np.nonzero(match), strict=True):
        star, source = stars[i], yuan[j]
        ids[ANCHOR, star.name]["yuan_line"] = source.line
        if i in core:
            equations[star.index] = source.period
        if match[:, j].sum() > 1:
            shared.append(dict(yuan_line=source.line, yuan_id=source.name, yuan_P=source.period,
                               equation0=star.index, id=star.name, r22_P=star.period,
                               angle_arcsec=f"{np.hypot(dx[i,j], dy[i,j]):.5f}",
                               dP_over_P=f"{frac[i,j]:.7f}", dVI=f"{star.vi-source.vi:.4f}"))
    ii, jj = np.nonzero(match[core])
    print(f"Yuan primary matches={len(ii)}, max angle={np.hypot(dx[ii,jj],dy[ii,jj]).max():.6f} arcsec, "
          f"max colour change={max(abs(stars[i].vi-yuan[j].vi) for i,j in zip(ii,jj,strict=True)):.4f} mag")
    return equations, shared


def earlier_anchor(raw, stars, ids, h16, out):
    macri = unique((line[:4], (i, line)) for i, line in lines(raw / "h15_t6.txt")
                   if line.startswith("C") and line[1:4].isdigit())
    faus = unique((f"F{int(t[0]):02d}", t) for n in (23, 24)
                  for line in page(raw / "F15.pdf", n).splitlines()
                  if (t := line.split()) and t[0].isdigit() and len(t) in (4, 12))
    hoff = unique((s.name, s) for s in h16)
    old = [s for s in stars if s.index >= 2574]
    curves = defaultdict(list)
    seen = set()
    for i, line in lines(raw / "h15_t8.txt"):
        if line[:4] in macri and (ANCHOR, line[:4]) in ids:
            obj, t, b, m, e, phase = line.split()
            key = (obj, t, b)
            require(key not in seen, f"repeated photometry {key}")
            seen.add(key)
            curves[obj].append((i, float(t), b, float(m), float(e)/1000, float(phase)/1000))
    log = {datetime.strptime(line[:11], "%Y %b %d").date().isoformat()
           for _, line in lines(raw / "h15_t1.txt") if line.startswith("20")}
    # Table 8's numerical time origin differs from the literal MJD definition in its header.
    dates = {d[:10] for d in Time([2450000+float(t) for _, t, _ in seen], format="jd").iso}
    require(dates == log, "H15 times vs Table 1 log")
    eq, rows = {}, []
    for s in old:
        key = ids[ANCHOR, s.name]
        e = dict(equation0=s.index, id=s.name, r22_P=s.period, H15_line="", P_obs="",
                 q_amplitude="", q_PL="", F15_id="", F15_P="", F15_arcsec="",
                 lc_start="", lc_end="", observations="", nights="", bands="", days="",
                 trial_n="", peak_P="", alternate_P="", peak_fraction="", alt_fraction="",
                 phase_coherence="", nights_within_1pct_peak="")
        if s.name in macri:
            lineno, line = macri[s.name]
            require((s.ra, s.dec) == (float(line[5:14]), float(line[15:23])), f"H15 position {s.name}")
            p = float(line[24:31])
            f_id = line[78:].strip()
            key.update(earlier_id="H15:" + s.name, earlier_line=lineno)
            lcs = curves[s.name]
            t, band, mag, error, phase = [np.array(a) for a in list(zip(*lcs, strict=True))[1:]]
            peak, alt, power, second, n = periodogram(t, band, mag, error)
            nights = np.floor(t+.5)
            recover = 0
            for night in np.unique(nights):
                others = nights != night
                recover += abs(periodogram(t[others], band[others], mag[others], error[others])[0]/peak - 1) < .01
            coherence = abs(np.mean(np.exp(2j*np.pi*(phase - t/p))))
            e.update(H15_line=lineno, q_amplitude=line[74], q_PL=line[76],
                     lc_start=lcs[0][0], lc_end=lcs[-1][0], observations=len(lcs),
                     nights=len(set(nights)), bands="".join(sorted(set(band))), days=f"{np.ptp(t):.4f}",
                     trial_n=n, peak_P=f"{peak:.5f}", alternate_P=f"{alt:.5f}",
                     peak_fraction=f"{power:.5f}", alt_fraction=f"{second:.5f}",
                     phase_coherence=f"{coherence:.6f}", nights_within_1pct_peak=recover)
        else:
            f_id = s.name
            src = hoff[f_id]
            require((s.ra, s.dec) == (src.ra, src.dec), f"H16 position {f_id}")
            p = src.period
            key.update(earlier_id="F15:" + f_id, earlier_line="Table1")
        if f_id:
            _, fp, ra, dec, *_ = faus[f_id]
            sep = 3600*np.hypot((s.ra - float(ra))*np.cos(np.radians(s.dec)), s.dec - float(dec))
            require(sep <= .5, f"F15 position {f_id}")
            e.update(F15_id=f_id, F15_P=fp, F15_arcsec=f"{sep:.5f}")
        eq[s.index] = p
        e.update(P_obs=p)
        rows.append(e)
    require(len(curves) == 17 and len(old) == 19, "anchor predecessor counts")
    evidence("periods.csv", rows, out)
    print(f"H15 photometry={len(seen)} data on {len(dates)} dates, "
          f"{sum(abs(float(r['peak_P']) / r['P_obs'] - 1) < .01 for r in rows if r['peak_P'])}/17 "
          "single-harmonic peaks within 1% of catalogue periods")
    return eq


def recheck(raw, out):
    by_host, ids, order, optical = release_rows(raw)
    h16, yuan = previous(raw)
    hst_log(raw, out)
    log = host_table(raw, by_host, ids, optical, h16, out)
    observed, shared = shared_yuan(by_host[ANCHOR], yuan, ids)
    observed.update(earlier_anchor(raw, by_host[ANCHOR], ids, h16[ANCHOR], out))
    require(observed.keys() == set(range(2150, 2593)), "tracing all 443 anchor periods")
    evidence("source_rows.csv", list(ids.values()), out)
    evidence("shared_stars.csv", shared, out)
    return by_host, order, observed, shared, log
