"""Trace older host selection, period changes and calibration standards into the SH0ES equations."""

from collections import Counter
import re

import numpy as np
from astropy.io import fits

from cepheids import FIELDS, H16, candidates, lines, previous, release_rows
from inputs import ARXIV, HOSTS, evidence, page, require, unique
from ladder import DATA, L

SOURCES = {
    "h16_t3.txt": (H16 + "3_mrt.txt", "89e020dbcc9dfb9e75a7a5b673fa90d692d9d52a2c56a64d1b752737eaa2e6d5"),
    "h16_t4.txt": (H16 + "4_ascii.txt", "84bf9c7332b589314e2f7d28bf982114132bdaa77a8f377163be6da48f98c9d3"),
    "A19.pdf": (ARXIV + "1909.10847v1", "420de8e61bbcf4aac265f21c66b581320855aebc22be0bbda688b8240362e511"),
}


def period_interval(observed, logp):
    """Allow one half unit of H16 printing and outward binary32 rounding in log10(P/10 d)."""
    require(len(observed) == len(logp) > 0 and np.all(observed > .0005), "missing or invalid period")
    logp = np.asarray(logp, dtype=np.float32)
    lower = np.nextafter(logp, np.float32(-np.inf)).astype(float)
    upper = np.nextafter(logp, np.float32(np.inf)).astype(float)
    lo = (observed-.0005)/10**(1+upper)-1
    hi = (observed+.0005)/10**(1+lower)-1
    ratio = observed/10**(1+logp.astype(float))-1
    # Maximum number of closed intervals covering any one correction.
    peak = max(np.sum((lo <= x) & (hi >= x)) for x in lo)
    return ratio, peak, max(lo), min(hi)


def selection(raw, h, earlier, now, match, path):
    t4 = re.sub(r"\^[ab]\s+", " ", (raw / "h16_t4.txt").read_text())
    rows = [t[1:] for line in t4.splitlines() if (t := line.split()) and t[0] == h]
    require(len(rows) == 1, f"missing or repeated H16 selection {h}")
    init, blue, red, color, wi, p, passed, drop_i, no_h, drop_h, ni, nh = (
        0 if s == "..." else int(s) for s in rows[0])
    require(init + blue + red + color + wi + p == passed and
            passed + drop_i == ni and passed + no_h + drop_h == nh, f"selection counts {h}")
    flags = Counter(star.flag for star in earlier)
    require(flags["O"] + flags["OH"] == ni and flags["H"] + flags["OH"] == nh and
            set(flags) <= {"O", "H", "OH", "X"}, f"flag mismatch {h}")
    std = [(i, s) for i, s in lines(raw / "h16_t3.txt") if s[:5].strip() == h]
    unique((s[6:13], i) for i, s in std)
    errors = np.array([(int(s[41:44]), int(s[52:55])) for _, s in std])
    require(np.all(errors > 0), f"local standard errors {h}")
    ids = Counter(s.name for s in earlier)
    copies = [str(s.line) for s in earlier if ids[s.name] > 1]
    near = Counter(earlier[j].flag for j in np.flatnonzero(match.any(axis=0)))
    x = [str(star.index) for i, star in enumerate(now)
         if any(earlier[j].flag == "X" for j in np.flatnonzero(match[i]))]
    return dict(host=h, standard_lines=f"{std[0][0]}-{std[-1][0]}", n_standard=len(std),
                med_sV_mmag=np.median(errors[:, 0]), med_sI_mmag=np.median(errors[:, 1]),
                initial=init, blue=-blue, red=-red, colour_error=-color, local_WI=-wi,
                period=-p, passed=passed, global_WI=-drop_i, optical=ni, no_H=-no_h,
                global_WH=-drop_h, NIR=nh, both=flags["OH"], extra_X=flags["X"],
                total=len(earlier), repeated_id_lines="+".join(copies),
                match_rule=path, old_O=near["O"], old_OH=near["OH"], old_H=near["H"],
                old_X=near["X"], X_equation0="+".join(x))


def recheck(raw, by_host, out):
    old, _ = previous(raw)
    _, _, _, optical = release_rows(raw)
    design = fits.getdata(raw / L).T
    refs = page(raw / "A19.pdf", 5).replace("NGC ", "N").replace("M 101", "M101")
    zobs = unique((t[0], float(t[4]) / 1000) for line in refs.splitlines() if (t := line.split()) and t[0] in FIELDS)
    cids = {s: h for h in HOSTS for s in HOSTS[h]}
    hel = {h: set() for h in FIELDS}
    header, *data = (raw / DATA).read_text().splitlines()
    require(header.split()[6] == "zHEL", "Pantheon redshift column")
    for line in data:
        if (t := line.split()) and t[0] in cids:
            hel[cids[t[0]]].add(t[6])
    earlier = dict(lines(raw / "h16_t5.txt"))
    flow, periods, details = [], [], []
    require(set(zobs) == set(old) == set(FIELDS)-{"N5643"}, "earlier fields")
    for h in FIELDS:
        if h not in old:
            continue
        stars, prior = by_host[h], old[h]
        same, _, match, _, _, frac = candidates(stars, prior)
        path = "position+period"
        if h == "N4536":
            path = "translated_ID+period"
            match = same & (abs(frac) <= .02)
        flow.append(selection(raw, h, prior, stars, match, path))
        i, j = np.where(match)
        idx = [stars[k].index for k in i]
        observed = np.array([prior[k].period for k in j])
        ratio, peak, lo, hi = period_interval(observed, design[idx, 41])
        change = []
        for x, y, z in zip(i, j, ratio, strict=True):
            new, prev = stars[x], prior[y]
            opt = optical.get((h, new.name))
            delta = new.vi - prev.vi
            if opt:
                di = float(opt[1][7]) - float(earlier[prev.line][53:59])
                change.append((di, delta, di-1.45*delta))
            details.append(dict(host=h, equation0=new.index, H16_line=prev.line, H16_flag=prev.flag,
                                H16_period=prev.period, rest_ratio_minus_one=f"{z:.9f}",
                                dVI=f"{delta:.4f}", dI=f"{di:.4f}" if opt else ""))
        agree = lo <= hi and len(i) > 1
        med = np.median(change, axis=0) if change else None
        dmu = -3.285*np.log10((1+zobs[h])/(1+np.median(ratio)))
        periods.append(dict(host=h, pairs=len(i), distinct_earlier=len(set(j)), one_factor_max=peak,
                            ratio_min=f"{min(ratio):.8f}", ratio_max=f"{max(ratio):.8f}",
                            common_lo=f"{lo:.8f}" if agree else "", common_hi=f"{hi:.8f}" if agree else "",
                            A19_z=f"{zobs[h]:.5f}", SN_zHEL="+".join(sorted(hel[h])),
                            A19_shift_mmag=f"{1000*dmu:.4f}" if agree else "",
                            optical_pairs=len(change), dI=f"{med[0]:.4f}" if change else "",
                            dVI=f"{med[1]:.4f}" if change else "", dWI=f"{med[2]:.4f}" if change else ""))
    evidence("selection.csv", flow, out)
    evidence("host_periods.csv", periods, out)
    if out:
        evidence("historical_matches.csv", details, out)
