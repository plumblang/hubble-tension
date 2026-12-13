"""Detector checks for the two possible shared Cepheids. No released rows are changed."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
import itertools
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

from archive import download, headers, read_pins, url
from cepheids import SOURCES, release_rows
from inputs import ANCHOR, HERE, evidence, prepare, require, unique, verify
from registration import register_filters

PINS = "dd64cc2520eeb3f56997b8dc0326111ea5cd9da7aa9ddab32e2ddbd83a94bd91"
PAIRS = ((2489, 2582), (2508, 2586))
SHAPE = (2051, 4096)


def prepare_images(raw, fetch):
    path = HERE / "pixel_ranges.csv"
    verify(path, PINS)
    with path.open() as stream:
        hashes = unique(((r["product"], r["bytes_inclusive"]), r["sha256"]) for r in csv.DictReader(stream))
    pins = read_pins()
    selected = {name: pins[name] for name, _ in hashes}
    download(raw, fetch, selected)
    parts = raw / "parts"
    if fetch:
        parts.mkdir(exist_ok=True, parents=True)

    def get(row):
        (name, span), digest = row
        if span == "all":
            prepare(raw, {name: (url(name), digest)}, fetch)
            with (raw / name).open("rb") as f:
                require(f.read(57600) == (raw / "headers" / name).read_bytes(), name)
            return
        dest = parts / (name + "." + span)
        if not dest.exists() and fetch:
            with NamedTemporaryFile(dir=parts) as tmp:
                subprocess.run(["curl", "-fsSL", "--proto", "=https", "--range", span, "--max-time", "90",
                                "--retry", "2", "--max-filesize", "14000000", url(name)],
                               stdout=tmp, check=True, timeout=280)
                staged = Path(tmp.name)
                verify(staged, digest)
                dest.hardlink_to(staged)
        verify(dest, digest)

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(get, hashes.items()))
    return sorted(selected)


def aperture_weights(radius, good):
    src = (radius <= .20) & good
    sky = (radius >= .24) & (radius <= .80) & good
    require(src.any() and sky.any(), "missing source or sky")
    return src.astype(float) - sky*(src.sum()/sky.sum())


def infrared(raw, name, stars):
    key = PAIRS[0 if name.startswith("ib1f97") else 1]
    with fits.open(raw / name) as hd:
        sci, err, dq = [hd[tag, 1].data for tag in ("SCI", "ERR", "DQ")]
        h = hd["SCI", 1].header
        require(hd[0].header["FILTER"] == "F160W" and h["BUNIT"] == "ELECTRONS/S", name)
        w = WCS(h, fobj=hd)
        centers = np.array([(stars[i].ra, stars[i].dec) for i in key])
        xy = w.all_world2pix(centers, 0)
        x, y = np.round(xy[0]).astype(int)
        box = np.s_[max(y - 12, 0):y + 13, max(x - 12, 0):x + 13]
        ys, xs = np.mgrid[box]
        ra, dec = w.all_pix2world(xs, ys, 0)
        angles = [np.hypot((ra-a)*np.cos(np.radians(d)), dec-d)*3600 for a, d in centers]
        weights = [aperture_weights(r, dq[box] == 0) for r in angles]
        a, b = [v > 0 for v in weights]
        load = np.array([v.ravel() for v in weights])
        flux = load @ sci[box].ravel()
        cov = (load*err[box].ravel()**2) @ load.T
        rho = cov[0, 1]/np.sqrt(cov[0, 0]*cov[1, 1])
        return dict(product=name, first=key[0], second=key[1], x0=f"{xy[0,0]:.3f}", y0=f"{xy[0,1]:.3f}",
                    x1=f"{xy[1,0]:.3f}", y1=f"{xy[1,1]:.3f}", separation_pix=f"{np.linalg.norm(xy[0]-xy[1]):.3f}",
                    n0=a.sum(), n1=b.sum(), shared=(a & b).sum(),
                    flagged0=((angles[0] <= .20) & ~a).sum(), flagged1=((angles[1] <= .20) & ~b).sum(),
                    flux0=f"{flux[0]:.4f}", flux1=f"{flux[1]:.4f}", rho_independent_pixels=f"{rho:.5f}")


@dataclass
class Image:
    name: str
    time: float
    wcs: WCS
    xy: np.ndarray
    start_row: int
    sci_offset: int
    dq_offset: int
    sci: np.ndarray
    err: np.ndarray
    dq: np.ndarray


def aligned(n):
    return ((n + 2879)//2880)*2880


def optical(raw, name, sky):
    def part(start, end=""):
        return (raw / "parts" / f"{name}.{start}-{end}").read_bytes()

    p, _ = headers(raw, name)
    require(p["FILTER"] == "F350LP" and p["EXPTIME"] == 785 and p["PROPOSID"] == 16198, name)
    block = part(83900000, 84279999)
    idx = block.index(b"XTENSION=")
    h = fits.Header.fromstring(block[idx:])
    start = 83900000 + idx + len(h.tostring())
    require(h["CCDCHIP"] == 1 and h["BUNIT"] == "ELECTRONS" and start % 2880 == 0, name)
    offsets = []
    for label, width in (("SCI", 4), ("ERR", 4), ("DQ", 2)):
        if label == "SCI":
            header = h
        else:
            header = fits.Header.fromstring(part(start, start + 5759))
            start += len(header.tostring())
        require((header["EXTNAME"], header["EXTVER"]) == (label, 2)
                and (header["NAXIS2"], header["NAXIS1"]) == SHAPE
                and header["BITPIX"] == (-32 if width == 4 else 16)
                and header.get("BZERO", 0) == 0 and header.get("BSCALE", 1) == 1,
                f"unexpected SCI,2 layout {name}")
        offsets.append((start, width))
        start += aligned(SHAPE[0]*SHAPE[1]*width)
    # Skip variable-size embedded headerlets by parsing top-level HDUs from the end of DQ,2.
    tail = part(168000000)[start - 168000000:]
    with fits.HDUList.fromstring(fits.PrimaryHDU().header.tostring().encode() + tail) as hd:
        require(sum(t.name in ("D2IMARR", "WCSDVARR") for t in hd) == 8, "missing distortion arrays")
        w = WCS(h, fobj=hd)
    coords = w.all_world2pix(sky, 0, quiet=True)
    hits = np.flatnonzero(((coords > 0) & (coords < SHAPE[::-1])).all(axis=1))
    require(len(hits) == 1, f"ambiguous optical footprint {name}")
    i = hits[0]
    row = round(coords[i, 1])
    first, end = row - 24, row + 25
    require(first >= 0 and end <= SHAPE[0], "truncated strip")
    images = []
    for start, width in offsets:
        data = part(start + first*SHAPE[1]*width, start + end*SHAPE[1]*width - 1)
        images.append(np.frombuffer(data, dtype=">f4" if width == 4 else ">i2").reshape(49, SHAPE[1]))
    return i, Image(name, p["EXPSTART"], w, coords[i], first, offsets[0][0], offsets[2][0], *images)


def patch(image):
    x = int(round(image.xy[0]))
    a = image.sci[:, x-80:x+81]
    require(a.shape == (49, 161), "truncated registration field")
    residual = a - np.median(a)
    noise = 1.4826*np.median(np.abs(residual))
    require(noise > 0, "flat registration field")
    a = np.clip(residual/noise, -2, 7)
    return gaussian_filter(a, .8)-gaussian_filter(a, 4), x-80


def register(group):
    ref = group[0]
    a, left = patch(ref)
    y, x = np.indices(a.shape)
    keep = (abs(y-24) <= 14) & (abs(x-80) <= 65) & (np.hypot(x-80, y-24) > 12)
    pixels = np.column_stack([x[keep]+left, y[keep]+ref.start_row])
    sky = ref.wcs.all_pix2world(pixels, 0)
    shifts, quality = [], []
    for row in group:
        b, left = patch(row)
        coords = row.wcs.all_world2pix(sky, 0)-[left, row.start_row]
        mask = ((coords[:, 1] > 7) & (coords[:, 1] < 41) &
                (coords[:, 0] > 8) & (coords[:, 0] < 152))
        require(mask.sum() > 0, "missing registration overlap")
        ref_vals = a[keep][mask]
        v = (ref_vals-ref_vals.mean())/ref_vals.std()
        sample = coords[mask]

        def correlation(u, v_shift):
            values = map_coordinates(b, (sample+[u, v_shift]).T[::-1], order=1, mode="nearest")
            return np.mean(v*(values-values.mean()))/np.std(values)

        best = max((correlation(i, j), i, j) for i in range(-9, 10) for j in range(-7, 8))
        for step in (.25, .0625):
            _, x0, y0 = best
            grid = itertools.product(range(-2, 3), repeat=2)
            best = max((correlation(x0+i*step, y0+j*step), x0+i*step, y0+j*step) for i, j in grid)
        quality.append(best[0])
        shifts.append(best[1:])
    return np.array(shifts), quality


def find_source(group, shifts):
    ref = group[0]
    y, x = np.mgrid[-11:12, -11:12]
    sky = ref.wcs.all_pix2world(np.column_stack([x.ravel(), y.ravel()])+ref.xy, 0)
    data = []
    for image, shift in zip(group, shifts, strict=True):
        xy = image.wcs.all_world2pix(sky, 0) + shift - [0, image.start_row]
        cut = map_coordinates(image.sci, xy.T[::-1], order=1).reshape(x.shape)
        data.append(cut-np.median(cut))
    stack = np.median(data, axis=0)
    cropped = stack[5:18, 5:18]
    delta = np.array(np.unravel_index(cropped.argmax(), cropped.shape))[::-1]-6
    require(max(abs(delta)) < 6, "source at search boundary")
    return ref.wcs.all_pix2world([ref.xy+delta], 0), delta


def photometry(image, shift, sky, radius):
    cx, cy = image.wcs.all_world2pix(sky, 0)[0] + shift - [0, image.start_row]
    i, j = round(cx), round(cy)
    window = np.s_[j-10:j+11, i-10:i+11]
    q, d, u = [a[window] for a in (image.sci, image.dq, image.err)]
    require(q.shape == (21, 21), "truncated aperture")
    y, x = np.indices(q.shape)
    r = np.hypot(y+j-10-cy, x+i-10-cx)
    src, bg = r <= radius, (r > 5) & (r <= 9) & (d == 0)
    require(bg.any() and src.any(), "empty aperture")
    sky_level = np.median(q[bg])
    signal = np.sum((q-sky_level)[src], dtype=float)
    return dict(x=cx, y=cy+image.start_row, n=int(src.sum()), flags=int(np.sum(d[src] != 0)),
                sky=sky_level, electrons=signal, err=np.linalg.norm(u[src].astype(float)))

def spectrum(time, values, periods, work=20000):
    require(len(time) >= 5 and len(np.unique(time)) == len(time) and np.isfinite(values).all(),
            "need distinct epochs and finite photometry")
    low, high = 1/75, 1/5
    n = 1 + int(np.ceil((high-low)*512*np.ptp(time)))
    require(1 < n <= work, "frequency work limit")
    freq = np.linspace(low, high, n)
    model = LombScargle(time-time.min(), values)
    power = model.power(freq, method="cython")
    best = np.argmax(power)
    return 1/freq[best], power[best], model.power(periods**-1, method="cython")


def time_series(raw, groups, stars, ir_rows, out):
    with (HERE / "shared_stars.csv").open() as f:
        links = unique((int(r["equation0"]), r) for r in csv.DictReader(f))
    epochs, results, alignments = [], [], []
    y22 = (raw / "y22_t2.txt").read_text().splitlines()
    h15 = unique((line[:4], line.split()) for line in (raw / "h15_t6.txt").read_text().splitlines()
                 if line.startswith("C") and line[1:4].isdigit())
    for pair, group in zip(PAIRS, groups, strict=True):
        i, j = pair
        root = links[i]["yuan_line"]
        yuan = y22[int(root)-1].split()
        require(links[j]["yuan_line"] == root and links[i]["yuan_id"] == yuan[0], "shared source")
        period = np.array([float(yuan[1]), float(h15[stars[j].name][3])])
        group.sort(key=lambda t: t.time)
        require(len(group) == 12, "one exposure per visit per pair")
        shifts, quality = register(group)
        sky, delta = find_source(group, shifts)
        for r in ir_rows:
            if r["first"] == i:
                alignments.append(register_filters(raw, group[0], sky, r["product"], aperture_weights))
        time = np.array([r.time for r in group])
        for radius in (1.5, 2., 2.5, 3.):
            a = [photometry(img, xy, sky, radius) for img, xy in zip(group, shifts, strict=True)]
            y = np.array([p["electrons"] for p in a])
            clean = np.array([p["flags"] == 0 for p in a])
            if radius == 2:
                for img, shift, corr, m in zip(group, shifts, quality, a, strict=True):
                    epochs.append(dict(equation0=i, other=j, product=img.name, mjd=f"{img.time:.7f}",
                                       shift_x=shift[0], shift_y=shift[1], field_r=f"{corr:.4f}",
                                       x=f"{m['x']:.3f}", y=f"{m['y']:.3f}", pixels=m["n"],
                                       flagged=m["flags"], sky=f"{m['sky']:.3f}",
                                       electrons=f"{m['electrons']:.3f}", err_pixels=f"{m['err']:.3f}"))
            peak, power, candidate = spectrum(time, y, period)
            omit = [spectrum(np.delete(time, k), np.delete(y, k), period)[0] for k in range(12)]
            control = spectrum(time[clean], y[clean], period)[0] if clean.sum() >= 5 else None
            results.append(dict(equation0=i, other=j, yuan_P=period[0], h15_P=period[1],
                                baseline=f"{np.ptp(time):.5f}", cycle_sep=f"{np.ptp(time)*abs(np.diff(1/period)[0]):.6f}",
                                delta_x=delta[0], delta_y=delta[1], radius=radius, peak_P=f"{peak:.5f}",
                                power=f"{power:.5f}", at_yuan=f"{candidate[0]:.5f}", at_h15=f"{candidate[1]:.5f}",
                                omit_min=f"{min(omit):.5f}", omit_max=f"{max(omit):.5f}",
                                no_flag_n=clean.sum(), no_flag_peak="" if control is None else f"{control:.5f}"))
            if radius == 2:
                print(f"{stars[i].name} / {stars[j].name}: F350LP {peak:.4f} d, catalogue {period} d")
    evidence("epoch_flux.csv", epochs, out)
    evidence("apertures.csv", results, out)
    evidence("registered_pixels.csv", alignments, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--fetch", action="store_true", help="download listed detector images or byte ranges")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    inputs = ("table2.tex", "optical_wes_R22_for19fromR16.dat", "R22_orig19_NIR.out", "y22_t2.txt", "h15_t6.txt")
    prepare(args.raw, {k: SOURCES[k] for k in inputs}, args.fetch)
    stars = {s.index: s for s in release_rows(args.raw)[0][ANCHOR]}
    sky = np.array([[stars[i].ra, stars[i].dec] for i, _ in PAIRS])
    ir_rows, groups = [], [[], []]
    for name in prepare_images(args.raw, args.fetch):
        if name.endswith("_flt.fits"):
            ir_rows.append(infrared(args.raw, name, stars))
        else:
            i, image = optical(args.raw, name, sky)
            groups[i].append(image)
    require(len(ir_rows) == 8, "F160W sample")
    evidence("shared_pixels.csv", ir_rows, args.out)
    time_series(args.raw, groups, stars, ir_rows, args.out)


if __name__ == "__main__":
    main()
