"""Compare the native drawing coordinates in the two pinned Hoyt publications."""

import re

import numpy as np

from calibration_points import SVG_PRECISION, axis, identify, linear, match
from inputs import HOSTS, evidence, require
from tips import FIELDS


def streams(raw):
    from pypdf import PdfReader

    pre, journal = (PdfReader(raw/name) for name in ("Hoyt.pdf", "Hoyt-j.pdf"))
    result = {}
    for fig, p, a, j, b in ((8, 16, "/Im9", 13, "/I21"), (9, 17, "/Im10", 14, "/I28"),
                            (16, 35, "/Im18", 28, "/I85")):
        data = pre.pages[p-1]["/Resources"]["/XObject"][a].get_data()
        obj = journal.pages[j-1]["/Resources"]["/XObject"][b]
        for _ in range(4):  # The journal wraps each plot in four single-image forms.
            obj = obj["/Resources"]["/XObject"]["/Im1"]
        require(data == obj.get_data(), f"Figure {fig} drawing differs between publications")
        result[fig] = data.decode("latin1")
    return result


def ticks(stream):
    segments = re.findall(r"^([.\d]+) ([.\d]+) m\n([.\d]+) ([.\d]+) l\n\nB$", stream, re.M)
    a, b = np.split(np.array(segments, float), 2, axis=1)
    major = abs(abs(a-b)-5) < 1.e-6
    return a[major[:, 1], 0], a[major[:, 0], 1]


def signed_axes(stream):
    # Matplotlib draws each negative tick's minus glyph separately from its digits.
    numeric = re.findall(r"1 0 -0 1 ([.\d]+) ([.\d]+) cm\nBT /F1 \d+ Tf\n[.\d]+ 0 Td\n"
                         r"\[ \(([.\d]+)\) \] TJ\nET\n([^\n]*-minus Do Q\n)?Q", stream)
    labels = np.array([(float(x), float(y), -float(v) if minus else float(v)) for x, y, v, minus in numeric])
    xt, yt = ticks(stream)
    require(len(labels)*2 == len(xt)+len(yt) and len(xt) and len(yt), "missing tick labels")

    def scale(pixels, rows, col):
        rows = rows[np.argsort(rows[:, col])]
        shift = np.sort(pixels).reshape(-1, 2).mean(1)-rows[:, col]
        require(np.ptp(shift) < 1.e-6, "tick label alignment")
        return axis(pixels, rows[:, 2])

    n = len(xt)//2
    return scale(xt, labels[:n], 0), scale(yt, labels[n:], 1)


def markers(stream, index, count):
    # Within each series the PDF translations accumulate.
    shifts = re.findall(rf"^1 0 0 1 ([-.\d]+) ([-.\d]+) cm /M{index} Do$", stream, re.M)
    require(len(shifts) == count, f"unexpected marker count /M{index}")
    return np.cumsum(np.array(shifts, float), axis=0)


def labels(stream):
    return ["".join(re.findall(r"\((.+?)\) Tj", text)).replace("\\", "")
            for text in re.findall(r"BT\n(.+?)\nET", stream, re.S)]


def figure8(stream, colours):
    x, y = signed_axes(stream)
    require(labels(stream)[1:] == ["F115W  F356W", "F115W  F444W (homog.)", "F115W  F444W"]
            and stream.count("/F3-DejaVuSerif-minus Do") == 3, "Figure 8 filter labels")
    blue, filled, hollow = (markers(stream, j, n) for j, n in ((2, 8), (3, 5), (4, 5)))
    bars = re.findall(r"^([.\d]+) ([.\d]+) m\n\1 ([.\d]+) l\n\nS$", stream, re.M)
    bx, top, bottom = np.array(bars, float).T
    # Data bars run downwards in PDF coordinates. Frame and legend run upwards.
    data = top > bottom
    centres = np.column_stack((bx[data], (top[data]+bottom[data])/2))
    np.testing.assert_allclose(centres, np.vstack((blue, filled)), atol=1.e-6, rtol=0)
    np.testing.assert_allclose(filled[:, 1], hollow[:, 1], atol=1.e-8, rtol=0)
    offset = x[0]*(filled[:, 0]-hollow[:, 0])
    np.testing.assert_allclose(offset, .041953107, atol=1.e-8, rtol=0)
    raw = np.vstack((blue, hollow))
    k, m = np.polyval(x, raw[:, 0]), np.polyval(y, raw[:, 1])
    s = abs(y[0])*(top[data]-bottom[data])/2
    order = match(colours, k, .0005)
    paths = re.findall(r"^([.\d]+) ([.\d]+) m\n([.\d]+) ([.\d]+) l\n\3 \4 l\n\nS$", stream, re.M)
    lines = [np.polyfit(np.polyval(x, v[::2]), np.polyval(y, v[1::2]), 1) for v in np.array(paths, float)]
    np.testing.assert_allclose([b for b, _ in lines], [-.86292384, -.889, -.944], atol=1.e-7, rtol=0)
    return np.column_stack((k, m, s, np.arange(len(raw)) >= len(blue)))[order], offset, lines


def figure9(stream):
    # Slope, intercept and offset have respectively three, two and one vertical red lines.
    lines = re.findall(r"1 0 0 RG /DeviceRGB cs\n([.\d]+) [.\d]+ m\n\1 [.\d]+ l", stream)
    positions, counts = np.unique(np.array(lines, float), return_counts=True)
    np.testing.assert_array_equal(counts, [3, 2, 1])
    groups = np.split(np.unique(ticks(stream)[0]), [4, 8])
    scales = ([-1.6, -1.2, -.8, -.4], [-5.20, -5.15, -5.10, -5.05], [-.15, 0., .15])
    medians = []
    for pos, pixels, values in zip(positions, groups, scales, strict=True):
        scale = np.polyfit(pixels, values, 1)
        np.testing.assert_allclose(np.polyval(scale, pixels), values, atol=1.e-8, rtol=0)
        medians.append(np.polyval(scale, pos))
    np.testing.assert_allclose(medians, [-.863, -5.117, .042], atol=.0005, rtol=0)
    return medians


def figure16(stream, errors):
    x, y = signed_axes(stream)
    require(labels(stream) == ["115ext,HST (mag)"] and
            re.findall(r"DejaVuSerif(?:-Italic)?-(uni03BC|minus)", stream) == ["uni03BC", "minus", "uni03BC"],
            "Figure 16 ordinate label")
    top, bottom, point = (markers(stream, j, len(errors)) for j in range(3))
    np.testing.assert_allclose(top[:, 0], bottom[:, 0], atol=1.e-8, rtol=0)
    np.testing.assert_allclose((top+bottom)/2, point, atol=1.e-8, rtol=0)
    half = abs(y[0])*(top[:, 1]-bottom[:, 1])/2
    # Identify hosts by their bar lengths alone, before comparing either axis.
    order = match(errors, half, 1.e-7)
    return np.polyval(x, point[order, 0]), np.polyval(y, point[order, 1]), half[order]


def anchored_residual(m, colour, s, n, beta):
    standardized = m-beta*colour
    require(0 < n < len(m) and (s[n:] > 0).all(), "missing anchor or uncertainty")
    intercept = np.average(standardized[n:], weights=s[n:]**-2)
    return intercept-standardized[:n], intercept


def line_stats(method, band, x, y, s, line=None):
    if line is None:
        (a, b), op, _, _ = linear(np.column_stack((np.ones(len(x)), x)), y, s)
    else:
        b, a = line
    residual = y-a-b*x
    chi2 = np.sum((residual/s)**2)
    row = dict(method=method, band=band, n=len(x), beta=b, intercept_at_zero=a, chi2=chi2,
               sd_sample=residual.std(ddof=1), sd_population=residual.std(), rms=np.sqrt(np.mean(residual**2)),
               chi2_per_dof="", se_fixed="", se_scaled="")
    if line is None:
        require(len(x) > 2, "no residual degrees of freedom")
        reduced = chi2/(len(x)-2)
        se = np.linalg.norm(op[1]*s)
        row.update(chi2_per_dof=reduced, se_fixed=se, se_scaled=se*np.sqrt(reduced))
    return {key: f"{v:.8f}" if isinstance(v, (float, np.floating)) else v for key, v in row.items()}


def compare_lines(points, archive, lines, medians, out):
    k, y, s, flags = points.T
    plotted = flags.astype(bool)
    identify(k, y, s, plotted, "PDF")
    rows = []
    for band, i in (("F356W", 0), ("F444W", 1)):
        for label, q in (("fit_plotted", plotted), ("fit_archive", archive)):
            mask = q == i
            rows.append(line_stats(label, band, k[mask], y[mask], s[mask]))
        mask = plotted == i
        rows.append(line_stats("figure8", band, k[mask], y[mask], s[mask], lines[i+1]))
    beta, intercept, offset = medians
    x = k+offset*plotted
    black_beta, black_zero = lines[0]
    pivot = (intercept-black_zero)/black_beta
    np.testing.assert_allclose([black_beta, pivot], [beta, (k-offset*plotted).mean()], atol=1.e-7, rtol=0)
    rows.append(line_stats("figure8", "combined", x, y, s, lines[0]))
    rows.append(line_stats("figure9_at_mean_k", "combined", x, y, s, (beta, intercept-beta*k.mean())))
    evidence("calibration_lines.csv", rows, out)
    print(f"Figure 9 medians {np.array(medians)}, mean(k) {k.mean():.8f}, "
          f"pivot implied by black line {pivot:.8f}")


def recheck(raw, fields, svg, archive, out):
    n = len(HOSTS)
    fig = streams(raw)
    points, offsets, lines = figure8(fig[8], np.array([float(r["colour"]) for r in fields]))
    np.testing.assert_allclose(points, svg, atol=SVG_PRECISION, rtol=0)
    k, m, s, plotted = points.T
    medians = figure9(fig[9])
    np.testing.assert_allclose(offsets, medians[2], atol=1.e-8, rtol=0)
    compare_lines(points, archive, lines, medians, out)
    x, z, half = figure16(fig[16], s[:n])
    colour = k+.080*archive
    np.testing.assert_allclose(x, colour[:n], atol=1.e-8, rtol=0)
    slope, fitted = np.polyfit(x, z+m[:n], 1)
    predicted, intercept = anchored_residual(m, colour, s, n, -.880)
    np.testing.assert_allclose([slope, fitted], [-.880, intercept], atol=2.e-8, rtol=0)
    np.testing.assert_allclose(predicted, z, atol=1.e-8, rtol=0)
    w = s[n:]**-2
    nominal = k+offsets.mean()*archive
    anchor = np.average([m[n:], nominal[n:], colour[n:]], weights=w, axis=1)
    np.testing.assert_allclose(anchor[[0, 2]], [-5.208, 1.549], atol=.0005, rtol=0)
    require(abs(anchor[1]-1.549) > .027, "Table 4 colour discrepancy")
    print(f"Figure 16: slope {slope:.9f}, intercept {intercept:.9f}, "
          f"max reversed difference {max(abs(z-predicted)):.3g}, "
          f"label-sign RMS {np.sqrt(np.mean((z+predicted)**2)):.8f}")
    print(f"NGC 4258 M, colours at offsets {offsets.mean():.8f} and 0.080: {anchor}")
    rows = []
    for i, h in enumerate(FIELDS):
        entry = dict(field=h, LW=fields[i]["LW"], plotted_LW="F444W" if plotted[i] else "F356W",
                     k8=f"{k[i]:.10f}", M8=f"{m[i]:.10f}", s8=f"{s[i]:.10f}",
                     x16="", z16="", s16="", external_minus_tip_080="")
        if i < n:
            entry.update(x16=f"{x[i]:.10f}", z16=f"{z[i]:.10f}", s16=f"{half[i]:.10f}",
                         external_minus_tip_080=f"{predicted[i]:.10f}")
        rows.append(entry)
    evidence("calibration_figures.csv", rows, out)
    return points, medians, z
