"""Compare earlier NGC 4258 photometry to Figure 7 without treating image marks as star IDs."""

import argparse
import csv
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.ndimage import find_objects, label, map_coordinates
from scipy.spatial import cKDTree

from apertures import index
from cmd_figures import read_figures
from edges import SOURCES, edge_1d, edge_2d, ell_radius, in_ellipse, read_catalogue
from inputs import evidence, prepare, require, unique
from tips import SOURCES as DOCUMENTS, read_masks


def shifts(number, size):
    angle = np.arange(number)*2*np.pi/number
    return size*np.column_stack((np.cos(angle), np.sin(angle)))


def interior(xy, image):
    x, y = xy.T
    h, w = image.shape
    return (x >= 20) & (x <= w-20) & (y >= 20) & (y <= h-20) & ((x > 305) | (y > 116))


def isolated(score):
    groups, n = label(score > 35/255, structure=np.ones((3, 3)))
    require(0 < n < 100_000, "empty or excessive marker segmentation")
    pts = []
    for j, box in enumerate(find_objects(groups), 1):
        dy, dx = (q.stop-q.start for q in box)
        if min(dx, dy) < 4 or max(dx, dy) > 7:
            continue
        block = score[box]*(groups[box] == j)
        if not 14 <= (block > 0).sum() <= 38:
            continue
        y, x = np.indices(block.shape)
        a, b = (block*x).sum()/block.sum(), (block*y).sum()/block.sum()
        pts.append([a+box[1].start, b+box[0].start])
    require(len(pts) > 0, "missing isolated markers")
    points = np.array(pts)
    return points[interior(points, score)]


def links(score, xy, ids, r, h, cut):
    points = isolated(score)
    tree = cKDTree(xy)

    def associate(p):
        d, j = tree.query(p, k=2)
        good = (d[:, 0] < .95) & (d[:, 1] > 2)
        keep = np.flatnonzero(good)
        require(len(set(j[keep, 0])) == len(keep), "one catalogue row matched twice")
        return keep, j[keep, 0], d[keep]

    idx, k, sep = associate(points)
    controls = [len(associate(points+off)[0]) for off in shifts(8, 12.)]
    matches = [dict(field=h, label=int(ids[p]), x=f"{points[j,0]:.3f}", y=f"{points[j,1]:.3f}",
                    nearest_pix=f"{d[0]:.3f}", next_pix=f"{d[1]:.3f}", radius=f"{r[p]:.5f}",
                    outside=int(r[p] >= cut)) for j, p, d in zip(idx, k, sep, strict=True)]
    return dict(field=h, isolated=len(points), candidates=len(k), outside=np.sum(r[k] >= cut),
                offset12="+".join(map(str, controls))), matches


def ring_score(score, xy):
    ring = xy[:, None]+shifts(16, 1.9)
    return map_coordinates(score, ring[..., ::-1].transpose(2, 0, 1), order=1).min(axis=1)


def split(r, statistic):
    """Single break maximizing between-group variance, with at least 10% in each segment."""
    require(len(r) == len(statistic) and 50 <= len(r) <= 200_000, "radial sample or work limit")
    ix = np.argsort(r)
    radius, v = r[ix], statistic[ix]
    j = np.arange(1, len(v))
    legal = (j >= .1*len(v)) & (j <= .9*len(v)) & (radius[:-1] < radius[1:])
    require(legal.any() and np.ptp(v) > 0, "unidentified radial transition")
    score = (np.cumsum(v)[:-1]-j*v.mean())**2/(j*(len(v)-j))
    best = int(np.argmax(np.where(legal, score, -1)))
    return radius[best+1], v[:best+1].mean(), v[best+1:].mean(), score[best]


def projected(xy, disk):
    def degrees(s):
        d, m, sec = map(float, s.split(":"))
        return np.sign(d)*(abs(d)+m/60+sec/3600)

    a0, d0 = np.radians([15*degrees(disk[0]), degrees(disk[1])])
    a, d = np.radians(xy.T)
    z = np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a-a0)
    east = np.cos(d)*np.sin(a-a0)/z
    north = (np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(a-a0))/z
    theta = np.radians(float(disk[4]))
    u = east*np.sin(theta)+north*np.cos(theta)
    v = east*np.cos(theta)-north*np.sin(theta)
    return 60*np.degrees(np.hypot(u, v*float(disk[2])/float(disk[3])))


def transition(h, panel, ids, sky, m, c, disk, cut, detail):
    r = ell_radius(sky, disk)
    xy = (np.column_stack((c, m))-panel.low)*panel.scale
    score = np.clip((panel.image[:, :, 2]-panel.image[:, :, 0])/255., 0, 1)
    summary, matches = links(score, xy, ids, r, h, cut)
    k = np.flatnonzero(interior(xy, score) & (np.abs(r-cut) < 1))
    require(len(k) <= 100_000, "ring work limit")
    z = ring_score(score, xy[k])
    controls = np.array([ring_score(score, xy[k]+off) for off in shifts(8, 12.)])
    v = (z > .15)-(controls > .15).mean(axis=0)
    row = dict(field=h, published=f"{cut:.2f}", n=len(k))
    best, low, high, gain = split(r[k], v)
    row.update(inferred=f"{best:.4f}", below=f"{low:.4f}", above=f"{high:.4f}", gain=f"{gain:.5f}")
    for name, mask in (("even", ids[k] % 2 == 0), ("odd", ids[k] % 2 == 1),
                       ("bright", m[k] < 24.15), ("faint", m[k] >= 24.15)):
        row[name] = f"{split(r[k][mask], v[mask])[0]:.4f}"
    for name, threshold in (("loose", .10), ("strict", .20)):
        value = (z > threshold)-(controls > threshold).mean(axis=0)
        row[name] = f"{split(r[k], value)[0]:.4f}"
    for name, radius in (("gnomonic", projected(sky[k], disk)), ("from_E", ell_radius(sky[k], disk, True))):
        pivot, _, _, change = split(radius, v)
        row[name] = f"{pivot:.4f}"
        row[name+"_gain"] = f"{change:.5f}"
    bins = []
    for lower, upper in zip((-1., -.5, -.3, -.1, 0., .4), (-.5, -.3, -.1, 0., .4, 1.), strict=True):
        use = (r[k] >= cut+lower) & (r[k] < cut+upper)
        bins.append(dict(field=h, start=f"{cut+lower:.2f}", stop=f"{cut+upper:.2f}", n=use.sum(),
                         actual=f"{np.mean(z[use] > .15):.4f}", offset=f"{np.mean(controls[:,use] > .15):.4f}",
                         excess=f"{np.mean(v[use]):.4f}"))
    if detail is not None:
        for i, j in enumerate(k):
            detail.writerow([h, int(ids[j]), f"{r[j]:.6f}", f"{xy[j,0]:.4f}", f"{xy[j,1]:.4f}",
                             int(z[i] > .15), int(np.sum(controls[:,i] > .15))])
    return row, bins, summary, matches, best


def apparent_edges(row, fit, m, c, r, inferred):
    c0, m0, a, b, slope = fit
    params = dict(colour=c0, m115=m0, ellipse_a=a, ellipse_b=b, field_slope=slope)
    bw, pct = float(row["kde_mag"]), float(row["percentile"])
    inside, side = in_ellipse(m, c, params)
    records = []
    for name, cut in (("table", float(row["halo_arcmin"])), ("profile", inferred)):
        keep = r >= cut
        use = keep & inside
        faint = np.sum(use & (side > 0))
        x, y = c[keep], m[keep]
        edge_c, edge_m, _, _, _ = edge_2d(y, x, bw, pct)
        lf = edge_1d(y, x, bw, c0)
        records.append(dict(field=row["field"], mask=name, threshold=f"{cut:.5f}", selected=len(x),
                            ellipse=use.sum(), published=row["n_fit"], faint=faint,
                            ratio=f"{faint/(use.sum()-faint):.3f}", published_ratio=row["contrast"],
                            colour=f"{edge_c:.5f}", m115=f"{edge_m:.5f}", LF=f"{lf:.4f}",
                            delta_std=f"{edge_m-m0+.863*(edge_c-c0):.5f}"))
    return records


def run(raw, fetch, out, detail):
    tips = index("tip_fields.csv")
    prepare(raw, {**SOURCES, "Hoyt.pdf": DOCUMENTS["Hoyt.pdf"]}, fetch)
    centres, anchor = read_figures(raw, fetch, tips, out)
    disk = read_masks(raw)["N4258-Halo"]
    changes, ranges, counts, links_all, edges = [], [], [], [], []
    with ZipFile(raw / "CCHP-JAGB.zip") as archive:
        groups = unique((band, group) for band, *group in read_catalogue(archive, "N4258"))
    require(groups.keys() == {"F444W", "F356W"}, "anchor bands")
    for h, panel in anchor.items():
        row = tips[h]
        ids, sky, m, c = groups[row["LW"]]
        result = transition(h, panel, ids, sky, m, c, disk, float(row["halo_arcmin"]), detail)
        change, bins, numbers, links_found, inferred = result
        changes.append(change)
        ranges.extend(bins)
        counts.append(numbers)
        links_all.extend(links_found)
        edges.extend(apparent_edges(row, centres[h], m, c, ell_radius(sky, disk), inferred))
        print(f"{h} {numbers['candidates']} isolated marker candidates. Strongest radial change "
              f"{inferred:.4f} arcmin vs {row['halo_arcmin']} printed")
    evidence("cmd_transitions.csv", changes, out)
    evidence("cmd_radial_bins.csv", ranges, out)
    evidence("cmd_associations.csv", counts, out)
    evidence("cmd_candidates.csv", links_all, out)
    evidence("cmd_edges.csv", edges, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
        with (args.out / "cmd_rows.csv").open("x", newline="") as stream:
            detail = csv.writer(stream, lineterminator="\n")
            detail.writerow(["field", "label", "radius", "x", "y", "ring", "offset_hits"])
            run(args.raw, args.fetch, args.out, detail)
    else:
        run(args.raw, args.fetch, args.out, None)


if __name__ == "__main__":
    main()
