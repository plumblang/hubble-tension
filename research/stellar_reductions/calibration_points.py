"""Read the two vector copies of Hoyt Figure 8 without assuming the filter grouping."""

import csv
from itertools import combinations

import numpy as np

from inputs import HERE, HOSTS, page, require, unique, verify
from model_figures import page_svg, path
from tips import FIELDS, table

SVG_PRECISION = .00004


def match(positions, targets, maximum):
    d = abs(positions[:, None]-targets)
    ok = d < maximum
    require(np.all(ok.sum(axis=1) == 1) and np.all(ok.sum(axis=0) == 1), "ambiguous plot identities")
    return ok.argmax(axis=1)


def axis(pixels, labels):
    # Both sides of the frame have a major tick at each labelled position.
    ticks = np.sort(pixels).reshape(-1, 2)
    require(len(ticks) == len(labels) and np.max(np.ptp(ticks, axis=1)) < .01, "mismatched ticks")
    line = np.polyfit(ticks.mean(1), labels, 1)
    np.testing.assert_allclose(np.polyval(line, ticks.mean(1)), labels, atol=.000015, rtol=0)
    return line


def figure(pdf, number, colour):
    xt, yt, bars, circles, filled, open_red, lines = [], [], [], [], [], [], []
    for element in page_svg(pdf, number).iter():
        p = element.attrib
        if "stroke" not in p or "d" not in p:
            continue
        xy = path(p)
        w, h = np.ptp(xy, axis=0)
        x, y = center = xy.min(0) + [w/2, h/2]
        if len(xy) == 2:
            if w < .01 and 3.39 < h < 3.43:
                xt.append(x)
            if h < .01 and 3.39 < w < 3.43:
                yt.append(y)
            if w < .01 and 7 < h < 43:
                bars.append((x, y, h/2))
            if 139 < w < 140 and 43 < h < 49:
                lines.append((p["stroke"], xy))
        elif 5.43 < w < 5.48 and 5.43 < h < 5.48:
            # The legend entries have no matching data bar.
            if len(xy) == 26 and p["fill"].startswith("rgb(4.7"):
                circles.append(center)
            elif len(xy) == 4 and p["fill"] == "none":
                (open_red if p["stroke"].startswith("rgb(100%") else filled).append(center)
    ab = axis(xt, np.arange(12, 17)/10.)
    cd = axis(yt, np.arange(-54, -46, 2)/10.)
    x, y, half = np.array(bars).T
    require(len(x) == 13 and len(circles) == 9 and len(open_red) == 6 and len(filled) == 5,
            "missing Figure 8 markers")
    b = np.column_stack((x, y))
    cb = np.array(circles)
    cb = cb[np.linalg.norm(cb[:, None]-b, axis=2).min(1) < .01]
    require(len(cb) == 8, "wrong Figure 8 legend")
    markers = np.vstack((cb, filled))
    j = match(x, markers[:, 0], .01)
    np.testing.assert_allclose(markers[j], b, atol=.01, rtol=0)
    q = j >= len(cb)
    raw = np.polyval(ab, x)
    absolute = np.polyval(cd, y)
    err = cd[0]*half
    red = np.array(open_red)
    red = red[np.min(abs(red[:, 1, None]-y[q]), axis=1) < .01]
    k = match(y[q], red[:, 1], .01)
    offset = raw[q]-np.polyval(ab, red[k, 0])
    raw[q] -= offset
    require(np.max(abs(offset-.042)) < .00008, "Figure 8 offset")
    order = match(colour, raw, .00052)
    slopes = {}
    for color, v in lines:
        label = "combined" if color.startswith("rgb(0%") else "444" if color.startswith("rgb(100%") else "356"
        require(label not in slopes, "duplicate fitted line")
        dx, dy = np.diff(v, axis=0)[0]
        slopes[label] = cd[0]*dy/(ab[0]*dx)
    require(set(slopes) == {"combined", "444", "356"}, "missing fitted line")
    return np.column_stack((raw, absolute, err, q))[order], slopes, np.mean(offset)


def printed_calibration(p, j):
    labels = ("F356W", "F444W", "Homogenized")
    preprint_page = page(p, 16)
    printed = table(preprint_page.split("Note")[0], labels, 7)
    require(printed["F356W"] == ["1.428", "-0.889", "0.281", "0.083", "7.04", "6"] and
            printed["F444W"] == ["1.330", "-0.944", "0.148", "0.015", "0.65", "3"] and
            printed["Homogenized"] == ["1.411", "-0.863", "0.206", "0.064", "7.77", "10"], "Table 3")
    # The journal has Figure 8 alongside Table 3 on the same lines.
    journal_page = page(j, 13)
    left = "\n".join(" ".join(line.split()[:7]) for line in journal_page.split("Note.")[0].splitlines())
    journal = table(left, labels, 7)
    require(journal["F356W"] == ["1.428", "-0.89", "0.28", "0.083", "7.0", "6"] and
            journal["F444W"] == ["1.330", "-0.94", "0.15", "0.015", "0.7", "3"] and
            journal["Homogenized"] == ["1.411", "-0.86", "0.21", "0.064", "7.8", "10"], "journal Table 3")
    pre_abs, journal_abs = preprint_page, page(j, 12)
    pre_rel, journal_rel = page(p, 18), page(j, 14)
    for text in (preprint_page, journal_page):
        caption = " ".join(text.split()).partition("Figure 8.")[2]
        require(all(fragment in caption for fragment in ("F356W (blue circles) and F444W", "(open red triangles)",
                                                         "(filled red triangles)", "F356W (dotted blue line)",
                                                         "F444W (dashed red line)")), "Figure 8 caption")
    for text in (preprint_page+page(p, 17)+pre_rel, journal_page):
        require(all(fragment in text for fragment in ("bootstrapping", "0.078 mag", "0.014 mag",
                                                      "reduced χ2 of 0.25", "reduced χ2 = 1.4")),
                "separate colour fit descriptions")
    for text in (pre_abs, journal_abs):
        require(all(fragment in text for fragment in ("agree to 0.001", "0.003 mag", "weighted average and median",
                                                      "dispersion equal to 0.09 mag")), "six-host HST comparison")
    # Poppler drops some journal equation glyphs, but preserves these four plus signs.
    for text, terms in ((pre_abs+pre_rel, ("mTi + µext", "∆mTij +", "mTi + β(ci", "4258 + β(c4258")),
                        (journal_abs+journal_rel, ("miT + µiext", "mijT +", "miT + (ci", "m4258 +"))):
        normalized = " ".join(text.split())
        require(all(t in normalized for t in terms), "signs in Equations 6, 7, 8 and 10")
    for text in (page(p, 35), page(j, 27)):
        require("changing the color offset from 0.042" in text and "0.080 mag shifts" in text,
                "alternative colour offset")
    return [float(printed[key][1]) for key in labels]


def read(raw, fields):
    p, j = raw/"Hoyt.pdf", raw/"Hoyt-j.pdf"
    published_slopes = printed_calibration(p, j)
    inventory = HERE/"mast_jwst.csv"
    verify(inventory, "97e8ec6cfed6f4ba44c7b7e86a0a16ce5d5baae3a0861411c66daf6345e9af8e")
    with inventory.open() as stream:
        products = unique((r["field"], r) for r in csv.DictReader(stream))
    require(tuple(f["field"] for f in fields) == FIELDS and set(products) == set(FIELDS), "field order")
    for f in fields:
        r = products[f["field"]]
        require(f["LW"] == r["LW"] and r["LW_product"].endswith("-"+r["LW"].lower()),
                f"archive filter {f['field']}")
    colours = np.array([float(r["colour"]) for r in fields])
    points, slopes, delta = figure(p, 16, colours)
    check, second, delta_j = figure(j, 13, colours)
    np.testing.assert_allclose(points, check, atol=SVG_PRECISION, rtol=0)
    for result in (slopes, second):
        np.testing.assert_allclose([result["356"], result["444"], result["combined"]],
                                   published_slopes, atol=.00015, rtol=0)
    require(abs(delta-delta_j) < .00002, "offset disagreement")
    print(f"Two Figure 8 copies agree to {np.max(abs(check-points)):.7f} mag. "
          f"F444W offset {delta:.7f}. Drawn slopes {slopes['356']:.6f}, {slopes['444']:.6f}, "
          f"{slopes['combined']:.6f}")
    return points, products


def linear(x, y, sigma):
    require(len(y) == len(sigma) == len(x) and (sigma > 0).all(), "fit weights")
    white = x/sigma[:, None]
    q, r = np.linalg.qr(white)
    require(np.linalg.matrix_rank(r) == x.shape[1], "singular calibration")
    op = np.linalg.solve(r, q.T/sigma)
    theta = op@y
    residual = y-x@theta
    return theta, op, np.sum((residual/sigma)**2), np.std(residual, ddof=1)


def colour_groups(col, y, err, q):
    out = []
    for mask in (~q, q):
        x = np.column_stack((np.ones(mask.sum()), col[mask]))
        theta, _, chi, sd_sample = linear(x, y[mask], err[mask])
        out.extend((theta[1], chi, sd_sample))
    return np.array(out)


def identify(col, y, err, q, source):
    # Exhaust all 5/8 splits without using the marker colours.
    target = np.array([-.889, 7.04, .083, -.944, .65, .015])
    scale = np.array([.001, .01, .001]*2)
    hits = []
    for inds in combinations(range(len(y)), 5):
        cut = np.zeros(len(y), bool)
        cut[list(inds)] = True
        dev = np.max(abs(colour_groups(col, y, err, cut)-target)/scale)
        hits.append((dev, inds))
    hits.sort()
    require(len(hits) == 1287 and hits[0][0] < .5 < hits[1][0], "no unique Table 3 split")
    np.testing.assert_array_equal(np.flatnonzero(q), hits[0][1])
    print(f"{source}: one split matches Table 3 slopes, chi2 and sample SD. Next closest maximum discrepancy "
          f"{hits[1][0]:.2f} last-place units.")


def external(papers, merged):
    def row(h):
        rows = {tuple(papers[h, sn][5:7]) for sn in HOSTS[h]}
        require(len(rows) == 1, f"R22 Table 6a host {h}")
        mu, s = map(float, rows.pop())
        tip, st = merged[h][:2]
        if tip == "⋯":
            require(st == "⋯", "partial HST uncertainty")
            return mu, s, 1., mu, s
        t = float(st)
        w = t*t/(s*s+t*t)
        return w*mu+(1-w)*float(tip), s*t/np.hypot(s, t), w, mu, s

    values = np.array([row(h) for h in HOSTS]+[(29.397, .032, 0., np.nan, np.nan)]*3)
    require(sum((values[:, 2] > 0) & (values[:, 2] < 1)) == 6, "HST reference set")
    return values.T


def compare_external(ceph, error, merged):
    both = [i for i, h in enumerate(HOSTS) if merged[h][0] != "⋯"]
    require(len(both) == 6, "six common HST hosts required")
    tip, s = np.array([merged[FIELDS[i]][:2] for i in both], float).T
    r = ceph[both]-tip
    weight = 1/(error[both]**2+s**2)
    # Median is monotone in each input. Only the two printed precisions enter this interval.
    limits = np.median(r)+np.array([-1, 1])*(.0005+.005)
    return r, np.average(r, weights=weight), np.median(r), np.std(r), limits
