"""Measure the apparent colour and F115W ellipses in Hoyt's 13 published Figure 7 panels."""

from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import tarfile

import numpy as np
from PIL import Image
from scipy.ndimage import label
from scipy.optimize import least_squares

from inputs import HOSTS, evidence, prepare, require, unique
from tips import FIELDS

ARCHIVE = "apjae29ebfigset7.tar.gz"
SOURCE = {
    ARCHIVE: ("https://content.cld.iop.org/journals/0004-637X/1002/1/11/revision1/" + ARCHIVE,
              "1c5bdc8664ea55cd283f9aa9027d11e59cd55174ed4d5ec25304169f382d9a90"),
}
# Figure order, leftmost colour tick and magnitude range. All three panels span one mag in colour.
AXES = {
    "M101": (.8, 23.2, 25.), "N1365": (.8, 25.3, 27.2), "N2442": (1., 25.7, 27.4),
    "N3972": (.8, 25.8, 27.6), "N4038": (.8, 25.5, 27.4),
    "N4258-Halo": (.8, 23.3, 25.1), "N4258-In": (.8, 23.3, 25.1), "N4258-Out": (.8, 23.3, 25.2),
    "N4424": (.8, 25., 26.9), "N4536": (.8, 25., 26.8), "N4639": (.8, 26., 27.8),
    "N5643": (1., 24.8, 26.7), "N7250": (.8, 25.9, 27.7),
}


def midpoints(active):
    group, n = label(active)
    return np.array([np.flatnonzero(group == i).mean() for i in range(1, n+1)])


def axes(pixels, field):
    dark = pixels.max(axis=2) < 95
    x = midpoints(dark.sum(0) > 350)
    y = midpoints(dark.sum(1) > 1200)
    require(len(x) == 10 and len(y) == 2, f"plot frame {field}")
    ticks = midpoints(dark[:, round(x[0]+7)])
    ticks = ticks[(ticks > y[0]+6) & (ticks < y[1]-6)]
    _, m0, m1 = AXES[field]
    step = .2 if field == "N2442" else .25
    tick_value = m0+(ticks-y[0])/(y[1]-y[0])*(m1-m0)
    require(len(ticks) >= 6 and np.max(np.abs(tick_value-step*np.round(tick_value/step))) < .004,
            f"incorrect magnitude ticks {field}")
    return x, y


def ellipse_fit(points):
    """Fit the outline in magnitude units, allowing rotated, noncircular ellipses."""
    require(12 <= len(points) < 100_000, "insufficient points or plot work limit")
    origin = points.mean(axis=0)
    u, v = (points-origin).T
    design = np.column_stack((u*u, u*v, v*v, u, v))
    coeff, _, rank, _ = np.linalg.lstsq(design, np.ones(len(points)), rcond=None)
    require(rank == 5, "degenerate conic")
    p, q, r, s, t = coeff
    quad = np.array([[p, q/2], [q/2, r]])
    mu = -.5*np.linalg.solve(quad, np.array([s, t]))
    e, d = np.linalg.eigh(quad/(1+mu@quad@mu))
    require(e[0] > 0, "curve is not an ellipse")
    angle = np.arctan2(d[1, 0], d[0, 0])

    def distance(params):
        c, m, a, b, theta = params
        u, v = (points-[c, m]).T
        j = (u*np.cos(theta)+v*np.sin(theta))/a
        k = (-u*np.sin(theta)+v*np.cos(theta))/b
        return (j**2+k**2-1)/(2*np.hypot(j/a, k/b)+1.e-9)

    sol = least_squares(distance, [*(origin+mu), *e**-.5, angle], loss="soft_l1", f_scale=.004)
    require(sol.success and 0 < sol.x[3] < sol.x[2], "unresolved ellipse")
    return np.r_[sol.x[:4], np.tan(sol.x[4])]


@dataclass
class Panel:
    image: np.ndarray
    low: np.ndarray
    scale: np.ndarray


def read_figures(raw, fetch, tips, out):
    require(set(AXES) == set(FIELDS) == tips.keys(), "unexpected fields")
    prepare(raw, SOURCE, fetch)
    centres, info, anchor = {}, [], {}
    with tarfile.open(raw / ARCHIVE) as archive:
        names = unique((r.name, r) for r in archive)
        expected = {f"apjae29ebf7_{n}_{kind}.jpg" for n in range(1, 14) for kind in ("hr", "lr")}
        require(names.keys() == expected, "Figure 7 set membership")
        for i, (h, (c0, m0, m1)) in enumerate(AXES.items(), 1):
            member = names[f"apjae29ebf7_{i}_hr.jpg"]
            require(member.isfile() and member.size < 2_000_000, "unexpected plot size")
            with archive.extractfile(member) as stream:
                data = stream.read()
            with Image.open(BytesIO(data)) as jpg:
                require(jpg.mode == "RGB" and 1797 <= jpg.width <= 1798 and 745 <= jpg.height <= 750, "plot axes")
                im = np.asarray(jpg, np.int16)
            x, y = axes(im, h)
            low = np.array([c0, m0])
            pixels = np.array([1., (y[1]-y[0])/(m1-m0)])
            red, green, blue = im.transpose(2, 0, 1)
            rows, cols = np.where((red-green > 100) & (red-blue > 100))
            curves = []
            for j in (0, 4):
                sel = (cols > x[j]) & (cols < x[j+1]) & (rows > y[0]+85) & (rows < y[1]-5)
                pixels[0] = x[j+1]-x[j]
                curves.append((np.column_stack((cols[sel], rows[sel]))-[x[j], y[0]])/pixels+low)
            difference = ellipse_fit(curves[0])-ellipse_fit(curves[1])
            fit = ellipse_fit(np.vstack(curves))
            centres[h] = fit
            table = np.array([float(tips[h][k]) for k in ("colour", "m115", "ellipse_a", "ellipse_b", "field_slope")])
            delta = fit-table
            info.append(dict(field=h, panel=i, c_min=c0, m_min=m0, m_max=m1, colour=f"{fit[0]:.6f}",
                             m115=f"{fit[1]:.6f}", a=f"{fit[2]:.6f}", b=f"{fit[3]:.6f}", slope=f"{fit[4]:.6f}",
                             dc=f"{delta[0]:.6f}", dm=f"{delta[1]:.6f}", da=f"{delta[2]:.6f}",
                             db=f"{delta[3]:.6f}", ds=f"{delta[4]:.6f}", split_c=f"{difference[0]:.6f}",
                             split_m=f"{difference[1]:.6f}", sha256=sha256(data).hexdigest()))
            if h in ("N4258-In", "N4258-Out"):
                pixels[0] = x[-1]-x[-2]
                dots = im[int(y[0]):int(y[1])+1, int(x[-2]):int(x[-1])+1]
                anchor[h] = Panel(dots.copy(), low, pixels)
    ebv = np.array([float(tips[h]["E_BV"]) for h in HOSTS])
    change = np.array([[float(r["dc"]), float(r["dm"])] for r in info if r["field"] in HOSTS])
    scale = ebv@change/(ebv@ebv)
    print(f"Host-only plot minus Table 2 per E(B-V): colour {scale[0]:.5f}, F115W {scale[1]:.5f}")
    for r in info:
        expected = float(tips[r["field"]]["E_BV"])*scale
        r.update(res_c=f"{float(r['dc'])-expected[0]:.6f}", res_m=f"{float(r['dm'])-expected[1]:.6f}")
    evidence("cmd_ellipses.csv", info, out)
    return centres, anchor
