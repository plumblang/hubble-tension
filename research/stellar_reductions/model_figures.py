"""Read the plotted stellar calculations, separately from the analytic fits."""

from collections import defaultdict
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import numpy as np

from inputs import require, unique


def values(s):
    return np.array([float(i) for i in re.findall(r"[-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?", s)])


def path(p):
    xy = values(p["d"]).reshape(-1, 2)
    if "transform" in p:
        a, b, c, d, x, y = values(p["transform"])
        xy = xy@np.array([[a, b], [c, d]])+[x, y]
    return xy


def page_svg(pdf, page):
    with TemporaryDirectory() as work:
        svg = Path(work)/"page.svg"
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), pdf, svg],
                       check=True, timeout=30)
        return ElementTree.parse(svg)


def panels(pdf, page):
    root = page_svg(pdf, page)
    panels = []
    for group in root.iter():
        if not group.get("id", "").startswith("source-"):
            continue
        paths = [el.attrib for el in group.iter() if "d" in el.attrib]
        circular = []
        for p in paths:
            if "fill-rule" in p and "fill" in p and p["d"].count("C ") == 8:
                xy = path(p)
                size = np.ptp(xy, axis=0)
                if (size > 2).all() and (size < 3).all() and abs(size[0]-size[1]) < .01:
                    circular.append((p["fill"], size.mean(), (xy.max(0)+xy.min(0))/2))
        if not circular:
            continue
        # A solar-mass glyph also contains a circle. Only the data have one repeated marker size.
        typical = np.median([d for _, d, _ in circular])
        dots = defaultdict(list)
        for color, diameter, center in circular:
            if abs(diameter-typical) < .01:
                dots[color].append(center)
        if sum(map(len, dots.values())) in (54, 10):
            panels.append((paths, dots))
    require(len(panels) == (2 if page == 10 else 1), f"ambiguous model figures on p. {page}")
    return panels


def tick_axis(ticks, count):
    # Major ticks are longer than minors. Use all labelled positions to calibrate.
    t, length = np.asarray(ticks).T
    marks = np.sort(t[length > .85*length.max()])
    require(len(marks) == count and np.max(np.abs(marks-np.linspace(*marks[[0, -1]], count))) < .01,
            "model tick spacing")
    return marks[0], marks[-1]


def geometry(paths, cepheid):
    xt, yt, legends, lines = [], [], [], []
    for p in paths:
        if "stroke" not in p or "L " not in p["d"]:
            continue
        q = path(p)
        if p["d"].count("L ") > 18:
            lines.append((p["stroke"], q))
        if len(q) != 2:
            continue
        (x, y), (v, w) = q
        if abs(x-v) < 1.e-5 and 0 < y-w < 2:
            xt.append((x, y-w))
        if abs(y-w) < 1.e-5 and 0 < v-x < 2:
            yt.append((y, v-x))
        if abs(y-w) < 1.e-5 and 20 < v-x < 30:
            legends.append((y, p["stroke"]))
    x0, x1 = tick_axis(xt, 7 if cepheid else 5)
    y1, y0 = tick_axis(yt, 7 if cepheid else 6)
    require(len(lines) == (9 if cepheid else 1) and len(legends) == (9 if cepheid else 0),
            "model legends")

    def coords(xy):
        return ((np.asarray(xy)-[x0, y0])/[x1-x0, y1-y0]) * ([.06, .30] if cepheid else [.40, 1.])

    return coords, unique(lines), [color for _, color in sorted(legends)]


def cepheids(pdf, table):
    points, comparison = [], []
    for crossing, (paths, dots) in enumerate(panels(pdf, 10), 2):
        coords, lines, order = geometry(paths, True)
        require(set(order) == lines.keys() == dots.keys(), "missing Cepheid curve")
        for mass, color in enumerate(order, 5):
            coefficient = table[mass][crossing-2]
            curve = coords(lines[color])
            slope = np.linalg.lstsq(curve[:, :1], curve[:, 1], rcond=None)[0][0]
            xy = np.array(sorted(dots[color], key=lambda q: q[0]))
            x, y = coords(xy).T
            require(len(x) == 6 and
                    max(abs(curve[:, 1]-curve[:, 0]*slope)) < .00004, "Cepheid plotted slope")
            model_x = 10.**x-1
            require(max(abs(model_x-np.arange(6)*.025)) < .0003, "Cepheid abscissae")
            estimate = x@y/(x@x)
            diff = (y-coefficient*x)*2500
            comparison.append(dict(mass=mass, crossing=crossing, B=coefficient,
                                   line_B=f"{slope:.5f}", line_minus_table=f"{slope-coefficient:.5f}",
                                   visible_points_B=f"{estimate:.5f}",
                                   max_abs_resid_mmag=f"{max(abs(diff)):.3f}"))
            for xi, log_l, delta in zip(model_x, y, diff, strict=True):
                points.append(dict(mass=mass, crossing=crossing, x_plot=f"{xi:.6f}",
                                   log_L_ratio=f"{log_l:.6f}", residual_mmag=f"{delta:.3f}"))
    return points, comparison


def tip(pdf, strength):
    (paths, dots), = panels(pdf, 12)
    coords, lines, _ = geometry(paths, False)
    path_data, = lines.values()
    plot, = dots.values()
    x, y = coords(np.array(sorted(plot, key=lambda a: a[0]))).T
    require(len(x) == 10 and abs(x[0]) < .001 and abs(y[0]-1) < .001 and
            np.all(np.diff(x) > 0) and np.all(np.diff(y) < 0), "TRGB plotted models")
    xx, yy = coords(path_data).T

    def published(x):
        return 1.04227*(1-.0466349*(1+x)**8.3889)

    def normalized(x):
        return (1-.04663*(1+x)**8.389)/(1-.04663)

    require(max(abs(yy-published(xx))) < .0001, "TRGB plotted fit")
    residual = 2.5*np.log10(y/y[0]/normalized(x))
    result = []
    for i, xi in enumerate(x):
        result.append(dict(x_plot=f"{xi:.6f}", L_ratio=f"{y[i]:.6f}", equation40=f"{published(xi):.6f}",
                           L_over_first=f"{y[i]/y[0]:.6f}", bracket_ratio=f"{normalized(xi):.6f}",
                           residual_mag=f"{residual[i]:.6f}"))
    require(x[0] < strength < x[1], "the witness is outside the first plotted interval")
    curve = 2.5*np.log10(normalized(strength))
    linear = 2.5*np.log10(np.interp(strength, x, y)/y[0])
    print(f"TRGB normalized witness: fit {curve:+.7f}, first chord {linear:+.7f}, "
          f"monotone lower endpoint {2.5*np.log10(y[1]/y[0]):+.7f} mag")
    return result
