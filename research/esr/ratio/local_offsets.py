"""Approximate differential ZTF photometric offsets, never an absolute anchor."""

import numpy as np
import pymupdf

from local_inputs import PAPERS
from releases import need, options, write

# Lacroix et al. Fig. 12. Raster pixels in the original embedded figures,
# x rightward, y down. Tick pairs determine both axes. Use the four bins
# bracketing the pilot. The end-bin extrapolation is constant.
FIGURES = {
    "early": (
        "2509.04073v1",
        13,
        (306.5, 744, 0.02, 0.08),
        (943.5, 672, 0, 0.15),
        [(258, 908.5), (406, 790.5), (555, 790), (704, 770.5)],
    ),
    "revised": (
        "2509.04073v2",
        12,
        (197, 716, 0, 0.06),
        (1055, 796, 0, 0.15),
        [(283, 981.5), (456, 962.5), (629, 950.5), (803, 933.5)],
    ),
}


def scale(px, ticks):
    a, b, v, w = ticks
    return v + (px - a) * (w - v) / (b - a)


def curve(label):
    _, _, x, y, marks = FIGURES[label]
    return np.array([[scale(i, x), scale(j, y)] for i, j in marks]).T


def run(args):
    rows = []
    for tag, (paper, page, x, y, marks) in FIGURES.items():
        with pymupdf.open(
            need(args, "https://arxiv.org/pdf/", paper, PAPERS[paper]), filetype="pdf"
        ) as doc:
            p = doc[page - 1]
            (item,) = p.get_images()
            if "Fig. 12:" not in p.get_text():
                raise ValueError("wrong figure")
            rgb, alpha = [pymupdf.Pixmap(doc, q) for q in item[:2]]
            shape = (rgb.height, rgb.width)
            mask = (
                np.frombuffer(rgb.samples, np.uint8).reshape(*shape, 3).max(axis=2)
                < 165
            ) & (np.frombuffer(alpha.samples, np.uint8).reshape(shape) > 170)
            for (i, j), (z, m) in zip(marks, curve(tag).T, strict=True):
                # Each sampled horizontal error bar covers the 90 pixels
                # around the center, apart from occlusion near the left axis.
                x0 = max(i - 45, 237 if tag == "early" else 200)
                window = mask[round(j) - 3 : round(j) + 4, x0 : i + 45]
                if np.max(window.mean(axis=1)) < 0.98:
                    raise ValueError((tag, z))
                rows.append(
                    [
                        tag,
                        paper,
                        page,
                        *x,
                        *y,
                        i,
                        j,
                        z,
                        m,
                        abs(2 * (y[3] - y[2]) / (y[1] - y[0])),
                    ]
                )
    write(
        args.out / "local_offsets.csv",
        "offset paper page px0 px1 z0 z1 py0 py1 m0 m1 i j z mag two_pixels_mag",
        rows,
    )


if __name__ == "__main__":
    run(options())
