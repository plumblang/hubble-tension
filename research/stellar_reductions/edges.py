"""What the public CCHP photometry can recover of the TRGB estimator."""

import csv
from io import TextIOWrapper
from zipfile import ZipFile

import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, label

from inputs import ANCHOR, HOSTS, evidence, require
from tips import read_tables

SOURCES = {
    "CCHP-JAGB.zip": ("https://zenodo.org/records/14502265/files/abiglee7/CCHP-JAGB-v1.zip?download=1",
                      "509fa70bff28337de5edb099b75b17266eed1537698c475e361f20bafeb7fdcd"),
}


def read_catalogue(archive, host):
    path = f"abiglee7-CCHP-JAGB-2199e79/{host.lower()}.csv"
    with archive.open(path) as sample:
        reader = csv.reader(TextIOWrapper(sample, encoding="utf-8"))
        header = next(reader)
        require(header[:5] == ["", "RA", "DEC", "RGC", "F115W"] and
                header[5:] in (["F444W"], ["F356W"], ["F444W", "F356W"]), f"unexpected columns {host}")
        rows = list(reader)
    data = np.array([[float(s) if s else np.nan for s in r] for r in rows])
    require(data.shape[1] == len(header) and np.all(np.isfinite(data[:, :5])), f"missing positions {host}")
    require(np.all(np.sum(np.isfinite(data[:, 5:]), axis=1) == 1), f"long-wave band {host}")
    require(len(np.unique(data[:, 1:3], axis=0)) == len(rows), f"repeated positions {host}")
    for col in range(5, data.shape[1]):
        group = data[np.isfinite(data[:, col])]
        require(len(set(group[:, 0])) == len(group), f"repeated row labels within {host} band")
        yield header[col], group[:, 0], group[:, 1:3], group[:, 4], group[:, 4]-group[:, col]


def ell_radius(sky, disk, from_east=False):
    """Semi-major axis through each point, in arcminutes on the tangent plane."""
    def angle(s):
        d, m, sec = map(float, s.split(":"))
        return np.sign(d)*(abs(d)+m/60+sec/3600)

    ra, dec = 15*angle(disk[0]), angle(disk[1])
    a, b, pa = map(float, disk[2:5])
    x = 60*(sky[:, 0]-ra)*np.cos(np.radians(dec))
    y = 60*(sky[:, 1]-dec)
    theta = np.radians(90-pa if from_east else pa)
    return np.hypot(x*np.sin(theta)+y*np.cos(theta), (x*np.cos(theta)-y*np.sin(theta))*a/b)


def in_ellipse(m, c, params):
    slope = float(params["field_slope"])
    dm, dc = m-float(params["m115"]), c-float(params["colour"])
    t = np.hypot(slope, 1)
    along = (dc+slope*dm)/t
    across = (dm-slope*dc)/t
    inside = (along/float(params["ellipse_a"]))**2 + (across/float(params["ellipse_b"]))**2 <= 1
    return inside, across


def edge_1d(m, c, bandwidth, centre, slope=0.):
    grid = 22 + .001*np.arange(5001)
    mag = m - slope*(c-centre)
    counts = np.histogram(mag[(c >= 1) & (c < 2)], np.r_[grid-.0005, grid[-1]+.0005])[0]
    density = gaussian_filter1d(counts.astype(float), bandwidth*1000, order=1)
    use = (grid >= 23.8) & (grid <= 24.6)
    require(np.max(density[use]) > 0, "missing luminosity edge")
    return grid[np.argmax(np.where(use, density, -np.inf))]


def edge_2d(m, c, bandwidth, percentile, project=True, step=.005):
    require(.0025 <= step <= .01 and 0 < percentile < 100 and bandwidth > 0, "invalid Hess grid or work limit")
    x = .5 + step*np.arange(1+round(2/step))
    y = 23.3 + step*np.arange(1+round(1.8/step))
    xx, yy = np.meshgrid(x, y)

    def edges(v):
        return np.r_[v-step/2, v[-1]+step/2]

    counts = np.histogram2d(m, c, bins=[edges(y), edges(x)])[0]
    dx = gaussian_filter(counts, bandwidth/step, order=(0, 1))
    dy = gaussian_filter(counts, bandwidth/step, order=(1, 0))
    score = dy
    if project:
        score = dy*np.maximum(dy, 0)/np.maximum(np.hypot(dx, dy), 1.e-12)
    domain = (xx >= 1) & (xx <= 2) & (yy >= 23.8) & (yy <= 24.6)
    peak = np.argmax(np.where(domain, score, -np.inf))
    cut = np.percentile(score[domain], percentile)
    require(cut > 0, "no positive tip component")
    regions = label(domain & (score >= cut), structure=np.ones((3, 3)))[0]
    selected = regions == regions.flat[peak]
    pts = np.column_stack((xx[selected], yy[selected]))
    center = pts.mean(axis=0)
    delta = pts-center
    eigen, axes = np.linalg.eigh(delta.T@delta/len(pts))
    require(eigen[0] > 0 and abs(axes[0, 1]) > 1.e-12, "degenerate tip component")
    return (*center, *np.sqrt(4*eigen), axes[1, 1]/axes[0, 1])


def anchor_edges(sky, m, c, disk, row, beta):
    field = row["field"]
    reddening = .86*float(row["E_BV"])
    m = m-reddening
    bw, pct, cut = map(float, (row["kde_mag"], row["percentile"], row["halo_arcmin"]))
    radius = ell_radius(sky, disk)
    summary = []
    for mode in ("projection", "half_grid", "vertical", "full_colour", "from_east", "no_disk"):
        keep = radius >= cut
        if mode == "from_east":
            keep = ell_radius(sky, disk, True) >= cut
        if mode == "no_disk":
            keep = np.ones(len(m), dtype=bool)
        x, y = c[keep].copy(), m[keep]
        if mode == "full_colour":
            x -= reddening
        included, across = in_ellipse(y, x, row)
        a, b, minor, major, slope = edge_2d(y, x, bw, pct, mode != "vertical",
                                             .0025 if mode == "half_grid" else .005)
        center = float(row["colour"])
        delta = (b-float(row["m115"])) - beta*(a-center)
        summary.append(dict(field=field, mode=mode, n=len(x), ellipse=included.sum(),
                            on_faint_side=(included & (across > 0)).sum(), paper_n=row["n_fit"],
                            colour=f"{a:.5f}", m115=f"{b:.5f}", minor=f"{minor:.5f}", major=f"{major:.5f}",
                            slope=f"{slope:.4f}", standardized_shift=f"{delta:.5f}",
                            LF=f"{edge_1d(y,x,bw,center):.3f}", LF_tilted=f"{edge_1d(y,x,bw,center,beta):.3f}"))
    return summary


def recheck(raw, fields, out):
    masks, _, _, _, (_, beta, _, _, _) = read_tables(raw)
    target = {r["field"]: r for r in fields}
    catalog, edges, indices = [], [], []
    with ZipFile(raw / "CCHP-JAGB.zip") as archive:
        require(archive.comment == b"2199e797c1d238f5a646ab935d116b84418c7e88", "Lee release revision")
        for host in (*HOSTS, ANCHOR):
            for band, ids, sky, mag, c in read_catalogue(archive, host):
                field, gap, percentiles = host, "", [""]*3
                if host == ANCHOR:
                    field = "N4258-In" if band == "F444W" else "N4258-Out"
                    disk = masks["N4258-Halo"]
                    percentiles = [f"{v:.3f}" for v in np.percentile(ell_radius(sky, disk), [10, 50, 90])]
                    edges.extend(anchor_edges(sky, mag, c, disk, target[field], beta))
                    indices.append(set(ids))
                else:
                    t = target[field]
                    distance = min(c)-.86*float(t["E_BV"])-float(t["colour"])-float(t["ellipse_a"])
                    require(distance > 0, f"possible host tip coverage {host}")
                    gap = f"{distance:.5f}"
                require(target[field]["LW"] == band, f"filter for {field}")
                catalog.append(dict(field=field, LW=band, n=len(c), min_RA=f"{sky[:,0].min():.6f}",
                                    max_RA=f"{sky[:,0].max():.6f}", min_dec=f"{sky[:,1].min():.6f}",
                                    max_dec=f"{sky[:,1].max():.6f}", min_c=f"{min(c):.3f}", max_c=f"{max(c):.3f}",
                                    red_gap=gap, r10=percentiles[0], r50=percentiles[1], r90=percentiles[2]))
    require(len(catalog) == 12 and len(indices) == 2 and len(indices[0] & indices[1]) == 60984, "Lee axes")
    evidence("colour_coverage.csv", catalog, out)
    evidence("edges.csv", edges, out)
    for r in edges:
        if r["mode"] == "projection":
            print(f"{r['field']} earlier catalogue: {r['ellipse']} vs {r['paper_n']} in published ellipse, "
                  f"diagnostic centroid ({r['colour']}, {r['m115']})")
