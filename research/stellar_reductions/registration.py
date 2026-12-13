"""Check the nominal WCS using optical and infrared field structure away from the variable."""

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.signal import correlate

from inputs import require


def read_wide(raw, image):
    row = round(image.xy[1])
    first = row - 400
    data = []
    for offset, width in ((image.sci_offset, 4), (image.dq_offset, 2)):
        a, b = [offset + t*4096*width for t in (first, row + 401)]
        sample = (raw / "parts" / f"{image.name}.{a}-{b-1}").read_bytes()
        data.append(np.frombuffer(sample, dtype=">f4" if width == 4 else ">i2").reshape(801, 4096))
    for large, small in zip(data, (image.sci, image.dq), strict=True):
        np.testing.assert_array_equal(large[376:425], small)
    return first, *data


def structure(im, dq):
    good = dq == 0
    use = np.where(good, im, np.median(im[good]))
    use = np.minimum(use, np.quantile(use, .99))
    residual = use - gaussian_filter(use, 9)
    scale = np.median(np.abs(residual - np.median(residual)))
    require(scale > 0, "missing field contrast")
    return gaussian_filter(np.clip(residual/scale, -3, 10), 1)


def translate(values, xy, ir, center, limit=150, width=160):
    """Integer translation maximizing correlation on the overlap, with both means removed."""
    i, j = center
    edge = width + limit
    left, top = max(0, i-edge), max(0, j-edge)
    patch = ir[top:j+edge+1, left:i+edge+1]
    ref = np.zeros((2*width+1, 2*width+1))
    mask = np.zeros_like(ref)
    x, y = (xy - center + width).T
    ref[y, x], mask[y, x] = values, 1
    ones = np.ones_like(patch)

    def cross(a, b):
        return correlate(a, b, mode="full", method="fft")

    counts = np.rint(cross(ones, mask))
    n = np.maximum(1, counts)
    a, b = cross(ones, ref), cross(patch, mask)
    numerator = cross(patch, ref) - a*b/n
    va, vb = cross(ones, ref*ref) - a*a/n, cross(patch*patch, mask) - b*b/n
    rho = numerator/np.sqrt(np.maximum(va*vb, 1.e-20))
    dy, dx = np.indices(n.shape)
    dx += left-i-width
    dy += top-j-width
    good = (counts >= 5000) & (va > 0) & (vb > 0) & (abs(dx) <= limit) & (abs(dy) <= limit)
    require(good.any(), "insufficient field for translation")
    k = np.unravel_index(np.argmax(np.where(good, rho, -np.inf)), rho.shape)
    u, v = int(dx[k]), int(dy[k])
    other = good & (np.hypot(dx-u, dy-v) > 4)
    require(other.any() and max(abs(u), abs(v)) < limit, "translation search exhausted")
    return (u, v), rho[k], np.max(rho[other]), int(counts[k])


def register_filters(raw, image, target, name, aperture_weights):
    first, optical, flags = read_wide(raw, image)
    with fits.open(raw / name) as hd:
        h = hd["SCI"].header
        w = WCS(h, fobj=hd)
        ir, dq = hd["SCI"].data.astype(float), hd["DQ"].data
        start = w.all_world2pix(target, 0)[0]
        i, j = np.rint(start).astype(int)
        y, x = np.mgrid[j-160:j+161, i-160:i+161]
        xy = np.column_stack([x.ravel(), y.ravel()])
        r = np.linalg.norm(xy-start, axis=1)
        xy = xy[(r > 22) & (r < 160)]
        world = w.all_pix2world(xy, 0)
        points = image.wcs.all_world2pix(world, 0, quiet=True)-[0, first]
        keep = ((points > 10) & (points < [4086, 791])).all(axis=1)
        points, xy = points[keep], xy[keep]
        low, high = int(points[:, 0].min())-10, int(np.ceil(points[:, 0].max()))+10
        smooth = structure(optical[:, low:high], flags[:, low:high])
        values = map_coordinates(smooth, (points-[low, 0]).T[::-1], order=1)
        other = structure(ir, dq)
        shift, peak, alternate, n = translate(values, xy, other, (i, j))
        halves = [translate(values[m], xy[m], other, (i, j))[0] for m in (xy[:, 1] <= j, xy[:, 1] > j)]
        cx, cy = start+shift
        i, j = round(cx), round(cy)
        box = np.s_[j-12:j+13, i-12:i+13]
        require(ir[box].shape == (25, 25), "IR aperture off detector")
        y, x = np.mgrid[box]
        ra, dec = w.all_pix2world(x, y, 0)
        a, d = w.all_pix2world([[cx, cy]], 0)[0]
        r = np.hypot((ra-a)*np.cos(np.radians(d)), dec-d)*3600
        weights = aperture_weights(r, dq[box] == 0)
        flux = np.sum(ir[box]*weights)
        sky = np.median(ir[box][weights < 0])
        return dict(optical=image.name, ir=name, ir_wcs=h["WCSNAME"], overlap=n, dx=shift[0], dy=shift[1],
                    peak=f"{peak:.5f}", alternative=f"{alternate:.5f}", lower_dx=halves[0][0],
                    lower_dy=halves[0][1], upper_dx=halves[1][0], upper_dy=halves[1][1],
                    x=f"{cx:.3f}", y=f"{cy:.3f}", arithmetic_flux=f"{flux:.4f}",
                    median_flux=f"{np.sum(ir[box][weights > 0] - sky):.4f}")
