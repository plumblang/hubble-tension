"""Reconstruct the F115W distances from the published two-dimensional tip centroids."""

import re
from math import hypot

import numpy as np

from inputs import ARXIV, HOSTS, evidence, page, require, unique

SOURCES = {
    "Hoyt.pdf": (ARXIV + "2503.11769v1", "95cbf18c42e84ae1f9a6a829c524324efbbc8078b36d82d1165165632d0460e5"),
    "Hoyt-j.pdf": ("https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf",
                   "860052ef88f2021609192536c99f9282ce63e08458747586d3d74b1f92b0bba7"),
}
ANCHORS = ("N4258-Halo", "N4258-In", "N4258-Out")
FIELDS = (*HOSTS, *ANCHORS)


def table(text, fields, count):
    def records():
        for line in text.splitlines():
            tokens = line.replace("NGC ", "N").split()
            if len(tokens) == count and tokens[0] in fields:
                yield tokens[0], tokens[1:]
    result = unique(records())
    require(set(result) == set(fields), f"missing fields {set(fields)-result.keys()}")
    return result


def read_masks(raw):
    masks = page(raw / "Hoyt.pdf", 8).replace("N4038/9b", "N4038")
    masks = masks.replace("N4258-Inner", "N4258-In").replace("N4258-Outer", "N4258-Out")
    return table(re.sub(r"(N\d{4})[ac]\b", r"\1", masks), FIELDS, 12)


def read_tables(raw):
    pre, journal = raw / "Hoyt.pdf", raw / "Hoyt-j.pdf"
    masks = read_masks(raw)
    tips = table(page(pre, 14), FIELDS, 12)
    final = table(page(pre, 20), HOSTS, 10)
    merged = table(page(journal, 20), HOSTS, 9)
    jtips = table(page(journal, 12), FIELDS, 13)
    for h in FIELDS:
        require(tips[h][:9] + tips[h][-1:] == jtips[h][:10], f"Table 2 changed {h}")
    require(final == table(page(journal, 15), HOSTS, 10), "Table 5 changed")
    calib = table(page(pre, 19), ("Homog.",), 9)
    require(calib == table(page(journal, 15), ("Homog.",), 9), "Table 4 changed")
    require(calib["Homog."] == ["IOH", "-5.208", "1.549", "0.016", "0.02", "0.009", "0.023", "0.036"],
            "anchor calibration and uncertainty terms")
    params = table(page(pre, 16).split("Note")[0], ("Homogenized",), 7)["Homogenized"]
    pivot, beta, sbeta = map(float, params[:3])
    offset = re.search(r"offset term equal to ([\d.]+) ±\n.*?\s(0\.\d+) mag", page(pre, 17))
    require(offset and offset.groups() == ("0.042", "0.03") and
            (pivot, beta, sbeta) == (1.411, -.863, .206), "homogenized fit")
    return masks, tips, final, merged, (pivot, beta, sbeta, *map(float, offset.groups()))


def common_extra_error(components, totals, half_digit=.0005):
    """What common amplitude could close the printed quadrature budgets after rounding?"""
    components, totals = np.asarray(components), np.asarray(totals)
    lo2 = (totals - half_digit)**2 - np.sum((components + half_digit)**2, axis=1)
    hi2 = (totals + half_digit)**2 - np.sum((components - half_digit)**2, axis=1)
    lo, hi = max(0, max(lo2)), min(hi2)
    require(hi >= lo, "no single added error amplitude works")
    return np.sqrt([lo, hi])


def null_weights(variance, dc, dq):
    # With fixed tip measurements this removes both slope terms, including their product.
    design = np.column_stack((np.ones(len(dc)), dc, dq))
    require(np.linalg.matrix_rank(design) == 3 and np.all(variance > 0), "unidentified colour projection")
    precision = design / variance[:, None]
    weights = precision @ np.linalg.solve(design.T @ precision, [1., 0., 0.])
    np.testing.assert_allclose(weights @ design, [1., 0., 0.], atol=1e-13, rtol=0)
    return weights


def recheck(raw, pairs, out):
    masks, tips, final, merged, params = read_tables(raw)
    pivot, beta, sbeta, offset, soffset = params
    fields = []
    for h in FIELDS:
        kde, pct, ebv, col, mag, b, a, n, contrast, slope, sig = tips[h]
        filt = final[h][0] if h in HOSTS else ("F356W" if h == "N4258-Out" else "F444W")
        cut, snr, lw_snr = masks[h][-3:]
        ratio_min = (float(b) - .0005) / (float(contrast) + .05)
        ratio_max = (float(b) + .0005) / (float(contrast) - .05)
        require(ratio_min <= float(sig) + .0005 and ratio_max >= float(sig) - .0005,
                f"inconsistent width/contrast {h}")
        fields.append(dict(field=h, LW=filt, halo_arcmin=cut, snr115=snr, snrLW=lw_snr,
                           kde_mag=kde, percentile=pct, E_BV=ebv, colour=col, m115=mag,
                           ellipse_b=b, ellipse_a=a, n_fit=n, contrast=contrast,
                           field_slope=slope, s_tip=sig))
    evidence("tip_fields.csv", fields, out)
    n = len(HOSTS)
    q = np.array([int(f["LW"] == "F444W") for f in fields])
    col, mag, s = (np.array([float(f[k]) for f in fields]) for k in ("colour", "m115", "s_tip"))
    c = col + q*offset
    w = s[n:]**-2
    m0, c0, q0 = (np.average(v[n:], weights=w) for v in (mag, c, q))
    dc, dq = c[:n] - c0, q[:n] - q0
    dist = 29.397 + mag[:n] - m0 - beta*dc
    tab4_dist = mag[:n] + 5.208 - beta*(c[:n] - 1.549)
    variance = np.array([float(r["a"])**2 + float(r["b"])**2 for r in pairs])
    u = null_weights(variance, dc, dq)
    ceph_rel = np.array([float(r["C"]) - 29.398 for r in pairs])
    projected = u @ (ceph_rel - mag[:n] + m0)
    np.testing.assert_allclose(projected, u @ (ceph_rel - dist + 29.397), atol=1e-13, rtol=0)
    comps, totals, rows = [], [], []
    for i, (h, r) in enumerate(zip(HOSTS, pairs, strict=True)):
        lw, _, mu, st, sa, _, sc, _, sm = final[h]
        i814, e814, jt, js, _, _, ceph, ec = merged[h]
        require(h == r["host"] and (jt, js, st) == (mu, sm, tips[h][-1])
                and (mu, sm) == (str(r["T"]), str(r["b"])), f"tip distance or error {h}")
        comps.append(tuple(map(float, (st, sa, sc))))
        totals.append(float(sm))
        ebv = float(tips[h][2])
        rows.append(dict(host=h, LW=lw, colour_std=f"{c[i]:.3f}", T=mu, T_rebuilt=f"{dist[i]:.6f}",
                         delta_mmag=f"{1000*(dist[i]-float(mu)):.3f}", s_T=sm, s_tip=st, s_A115=sa,
                         s_A115_text=f"{.86*(.16*ebv if ebv > .06 else .01):.5f}", s_col=sc,
                         s_col_eq9=f"{abs(c[i]-pivot)*sbeta:.5f}", s_quad=f"{hypot(*comps[-1]):.6f}",
                         d_by_beta=f"{dc[i]:.7f}", d_by_offset=f"{beta*dq[i]:.7f}",
                         u=f"{u[i]:.8f}", T814=i814, s814=e814, C_Table6=ceph, sC_Table6=ec))
    evidence("tips.csv", rows, out)
    lo, hi = common_extra_error(comps, totals)
    print(f"NGC 4258 F115W m={m0:.7f} ± {w.sum()**-.5:.7f}, c={c0:.7f}, q444={q0:.7f}")
    print(f"Table 4 shift={np.mean(tab4_dist-dist):.7f} mag. "
          f"Common extra error consistent with Table 5 rounding: [{lo:.7f},{hi:.7f}] mag")
    db, do = (np.average(v, weights=1/variance) for v in (dc, beta*dq))
    print(f"Mean d response to beta={db:.7f}, offset={do:.7f}. "
          f"Separate absolute changes={abs(db*sbeta):.7f}, {abs(do*soffset):.7f} mag")
    print(f"Fixed-centroid projection={projected:.7f} mag. "
          f"Host-only proxy scale before/after projection: {np.sum(1/variance)**-.5:.7f}, "
          f"{np.sqrt((u*u)@variance):.7f} mag")
    return fields
