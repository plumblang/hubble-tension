"""Count repeated objects across overlapping surveys. Matching is not a covariance."""

import numpy as np
from scipy.spatial import cKDTree

from galaxy_inputs import Sky
from releases import options, write
from spectra_inputs import read

# isort: split
from observations import C

SAMPLES = {
    "boss1": ("BOSS", 0.2, 0.5),
    "boss2": ("BOSS", 0.4, 0.6),
    "boss3": ("BOSS", 0.5, 0.75),
    "lrg16": ("combined", 0.6, 1),
    "lrg16rec": ("reconstructed", 0.59, 1.04),
    "qso16": ("eQSO", 0.8, 2.2),
    "lrg1": ("LRG", 0.4, 0.6),
    "lrg2": ("LRG", 0.6, 0.8),
    "lrg3": ("LRG", 0.8, 1.1),
    "qso": ("QSO", 0.8, 2.1),
    "bgs": ("BGS", 0.1, 0.4),
    "elg1": ("ELG", 0.8, 1.1),
    "elg2": ("ELG", 1.1, 1.6),
    "eq2_elg": ("ELG", 1.4, 1.6),
    "eq2_qso": ("QSO", 1.4, 1.6),
}
PAIRS = (
    ("boss2", "lrg1"),
    ("boss1", "bgs"),
    ("boss1", "boss2"),
    ("boss2", "boss3"),
    ("boss3", "lrg2"),
    ("boss3", "lrg16"),
    ("lrg16", "lrg2"),
    ("lrg16", "lrg3"),
    ("lrg16", "qso16"),
    ("qso16", "qso"),
    ("qso16", "dr16q"),
    ("qso", "dr16q"),
    ("eq2_qso", "dr16q"),
    ("eq2_elg", "eq2_qso"),
    ("lrg3", "elg1"),
    ("lrg3", "qso"),
    ("elg2", "qso"),
)


def xyz(ra, dec):
    a, d = np.deg2rad(ra), np.deg2rad(dec)
    c = np.cos(d)
    return np.column_stack((c * np.cos(a), c * np.sin(a), np.sin(d)))


def match(left, right, shift):
    a, b = left[:3], right[:3]
    ra = a[0] + shift / np.cos(np.deg2rad(a[1])) / 3600
    d = cKDTree(xyz(ra, a[1])).sparse_distance_matrix(
        cKDTree(xyz(*b[:2])), 2 * np.sin(np.deg2rad(1 / 3600)), output_type="ndarray"
    )
    i, j = d["i"], d["j"]
    angle = np.rad2deg(2 * np.arcsin(d["v"] / 2)) * 3600
    v = C * (np.log1p(a[2, i]) - np.log1p(b[2, j]))
    for pixel, speed in [(1, 300), (1, 1000), (2, 1000), (2, None)]:
        use = angle <= pixel
        if speed is not None:
            use &= abs(v) <= speed
        ia = np.bincount(i[use], minlength=a.shape[1])
        ib = np.bincount(j[use], minlength=b.shape[1])
        singles = use & (ia[i] == 1) & (ib[j] == 1)
        if np.any(singles):
            dz = v[singles]
            stats = [
                float(np.median(dz)),
                float(np.median(abs(dz))),
                float(np.quantile(abs(dz), 0.95)),
            ]
        else:
            stats = [""] * 3
        yield [
            shift,
            pixel,
            speed or "",
            a.shape[1],
            b.shape[1],
            sum_fast(use),
            sum_fast(ia),
            sum_fast(ib),
            sum_fast(singles),
            *stats,
        ]


def sum_fast(v):
    return int(np.count_nonzero(v))


def run(a):
    sky = Sky(a)
    data = read(a)
    valid = np.isfinite(data["z"]) & (data["z"] >= 0.8) & (data["z"] < 2.2)
    reference = np.array([data[k][valid] for k in ("RAJ2000", "DEJ2000", "z")])

    def load(code):
        if code == "dr16q":
            return reference
        return np.column_stack(list(sky.select(*SAMPLES[code])))

    rows = []
    for x, y in PAIRS:
        a1, a2 = load(x), load(y)
        for shift in (0, 600, -600):
            for v in match(a1, a2, shift):
                rows.append([x, y, *v])
        print(x, y, rows[-11][10], flush=True)
    write(
        a.out / "galaxy_overlap.csv",
        "left right ra_shift_arcsec max_arcsec max_km_s left_n right_n pairs left_ids right_ids isolated median_signed median_abs p95_abs",
        rows,
    )


if __name__ == "__main__":
    run(options())
