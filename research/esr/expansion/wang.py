"""Recover DESI low-z individual marker coordinates and the four clock contrasts."""

from dataclasses import dataclass
import numpy as np
import pymupdf
from scipy.stats import rankdata

from observations import K, options, fetch, write

BASE = "https://arxiv.org/pdf/"
PDF = "2601.07345v2"
PIN = "fee21acae205849cfaec92df23bf490f6e70fe109d2f6c46a2d63696d04badb1"
COUNT = np.array([178, 590, 617, 330, 106, 479, 615, 514])
PRINTED = np.array(
    [
        [0.06, 8.33, 0.08],
        [0.09, 7.73, 0.05],
        [0.14, 7.33, 0.05],
        [0.17, 6.62, 0.07],
        [0.07, 8.87, 0.07],
        [0.10, 8.54, 0.04],
        [0.14, 8.08, 0.04],
        [0.18, 7.95, 0.05],
    ]
)
EARLY = np.array([0, 1, 4, 5])
LATE = EARLY + 2
LABELS = ("low13", "low24", "high13", "high24")
REPEATS = 4096
SEED = 1707345


@dataclass
class Galaxies:
    z: np.ndarray
    age: np.ndarray
    mass: np.ndarray
    tau: np.ndarray
    metal: np.ndarray
    rank: np.ndarray

    def groups(self, indices=None):
        ix = np.arange(len(self.z)) if indices is None else indices
        high = self.mass[ix] > np.median(self.mass[ix])
        bins = []
        for group in (False, True):
            pick = ix[high == group]
            z = self.z[pick]
            k = np.searchsorted(np.linspace(z.min(), z.max(), 5)[1:-1], z, side="right")
            bins.extend(pick[k == j] for j in range(4))
        return bins

    def summarize(self, bins):
        stats = []
        for indices in bins:
            t = self.age[indices]
            med = np.median(t)
            stats.append(
                [self.z[indices].mean(), med, np.median(abs(t - med)) / np.sqrt(len(t))]
            )
        return np.array(stats)


def recover(args):
    path = args.cache / PDF
    if args.offline and not path.is_file():
        raise FileNotFoundError(path)
    fetch(args.cache, BASE, PDF, PIN)
    with pymupdf.open(stream=path.read_bytes(), filetype="pdf") as pdf:
        paths = pdf[10].get_drawings()
        axes = np.array([list(t["rect"]) for t in paths])
        bars = np.array([list(t["rect"]) for t in pdf[11].get_drawings()])
    points = [p for p in paths if p["type"] == "fs" and len(p["items"]) == 8]
    pos = np.array([list(p["rect"]) for p in points]).reshape(4, 3429, 4)
    rgb = np.array([p["fill"] for p in points]).reshape(4, 3429, 3)
    x = (pos[:, :, 0] + pos[:, :, 2]) / 2
    y = (pos[:, :, 1] + pos[:, :, 3]) / 2
    if np.any(x != x[0]) or np.any(rgb != rgb[0]):
        raise ValueError("redshift / dispersion alignment")
    # Rank from dark to light is reversed on the paper's velocity colour bar.
    # Only match on ranks, without claiming a velocity measurement in km/s.
    rank = rankdata(-(rgb[0] @ np.array([0.2126, 0.7152, 0.0722]))) / len(x[0])

    def axis(values, indices, ticks, column=1):
        marks = axes[indices, column]
        fit = np.polyfit(marks, ticks, 1)
        if np.max(abs(np.polyval(fit, marks) - ticks)) > 1e-5:
            raise ValueError("Fig. 4 ticks")
        return np.polyval(fit, values)

    g = Galaxies(
        axis(x[0], np.arange(3431, 3446, 2), np.arange(1, 9) * 0.025, 0),
        axis(y[0], np.arange(3505, 3512, 2), np.arange(4) * 5),
        axis(y[3], np.arange(24425, 24436, 2), np.arange(6) * 0.5 + 10),
        axis(y[1], np.arange(10477, 10486, 2), np.arange(5) * 0.25),
        axis(y[2], [17460, 17462], [1, 2]),
        rank,
    )
    # Independent redshift and age readout from the eight error bars of Fig. 5.
    xfit = np.polyfit(bars[9:17, 0], np.arange(6, 22, 2) / 100, 1)
    yfit = np.polyfit(bars[42:49, 1], np.arange(13, 20) / 2, 1)
    markers = bars[np.r_[78:82, 90:94]]
    vec = np.column_stack(
        [
            np.polyval(xfit, markers[:, 0]),
            np.polyval(yfit, (markers[:, 1] + markers[:, 3]) / 2),
            abs(yfit[0]) * (markers[:, 3] - markers[:, 1]) / 2,
        ]
    )
    bins = g.groups()
    if not np.array_equal(list(map(len, bins)), COUNT):
        raise ValueError("Table 2 counts")
    recomputed = g.summarize(bins)
    if (
        np.any(abs(recomputed - vec) > np.array([1e-6, 6e-5, 3e-6]))
        or np.max(abs(PRINTED - vec)) > 0.007
    ):
        raise ValueError("Figs. 4/5 or Table 2 disagree")
    return g, vec


def aggregate(bins):
    z, t, s = bins.T
    dt = t[EARLY] - t[LATE]
    err = np.hypot(s[EARLY], s[LATE])
    mid = (z[EARLY] + z[LATE]) / 2
    h = K * (z[LATE] - z[EARLY]) / (dt * (1 + mid))
    e = abs(h * err / dt)
    w = e ** (-2)
    return np.column_stack([mid, dt, err, h, e, w / w.sum()]), (
        np.average(h, weights=w),
        1 / np.sqrt(w.sum()),
    )


def resample(g):
    rng = np.random.default_rng(SEED)
    fixed = np.empty((REPEATS, 8, 3))
    for i, b in enumerate(g.groups()):
        draw = rng.choice(b, size=(REPEATS, len(b)))
        age = g.age[draw]
        t = np.median(age, axis=1)
        s = np.median(abs(age - t[:, None]), axis=1) / np.sqrt(len(b))
        fixed[:, i] = np.column_stack([g.z[draw].mean(axis=1), t, s])
    reselect = np.array(
        [
            g.summarize(g.groups(rng.integers(len(g.z), size=len(g.z))))
            for _ in range(REPEATS)
        ]
    )
    return fixed, reselect


def boot_stats(g, fixed, reselect):
    baseline = g.summarize(g.groups())
    weights = aggregate(baseline)[0][:, -1]
    summaries = []
    for tag, boot in (("within", fixed), ("reselect", reselect)):
        ages = boot[:, :, 1]
        dt = ages[:, EARLY] - ages[:, LATE]
        figures = np.array([aggregate(t)[0] for t in boot])
        rates = figures[:, :, 3]
        estimates = (figures[:, :, -1] * rates).sum(axis=1)
        for name, v in [
            *zip(LABELS, dt.T, strict=True),
            ("mass13", dt[:, 0] - dt[:, 2]),
            ("mass24", dt[:, 1] - dt[:, 3]),
            ("H_weighted", estimates),
            ("H_fixed_weights", rates @ weights),
        ]:
            summaries.append(
                [
                    tag,
                    name,
                    len(v),
                    np.std(v, ddof=1),
                    *np.quantile(v, [0.025, 0.16, 0.5, 0.84, 0.975]),
                    int(sum(v <= 0)),
                ]
            )
    return summaries


def main():
    args = options()
    g, vec = recover(args)
    bins = g.groups()
    data = g.summarize(bins)
    group = np.empty(len(g.z), int)
    for j, idx in enumerate(bins):
        group[idx] = j
    write(
        args.out / "wang_markers.csv",
        "index bin z age_Gyr log_mass tau_Gyr metallicity_solar dispersion_rank",
        [
            [
                i,
                int(group[i]),
                g.z[i],
                g.age[i],
                g.mass[i],
                g.tau[i],
                g.metal[i],
                g.rank[i],
            ]
            for i in range(len(g.z))
        ],
    )
    rows = []
    for tag, v in (("printed", PRINTED), ("figure5", vec), ("figure4", data)):
        r, (h, e) = aggregate(v)
        if tag != "printed" and (abs(h - 71.33) > 0.01 or abs(e - 3.45) > 0.001):
            raise ValueError((tag, h, e))
        for name, t in zip(LABELS, r, strict=True):
            rows.append([tag, name, *t, h, e])
        print(tag, h, e, flush=True)
    write(
        args.out / "wang_pairs.csv",
        "source pair z dt_Gyr sigma H H_sigma weight pooled stat",
        rows,
    )
    fixed, reselect = resample(g)
    write(
        args.out / "wang_bootstrap.csv",
        "method value draws sd p025 p16 median p84 p975 nonpositive",
        boot_stats(g, fixed, reselect),
    )
    write(
        args.out / "wang_bins.csv",
        "bin n z_print t_print s_print z5 t5 s5 z4 t4 s4 boot_sd remade_sd",
        [
            [
                i,
                n,
                *PRINTED[i],
                *vec[i],
                *data[i],
                np.std(fixed[:, i, 1], ddof=1),
                np.std(reselect[:, i, 1], ddof=1),
            ]
            for i, n in enumerate(COUNT)
        ],
    )
    write(
        args.out / "wang_cov.csv",
        "method bin " + " ".join(f"age{i}" for i in range(8)),
        [
            [tag, j, *row]
            for tag, samples in [("within", fixed), ("reselect", reselect)]
            for j, row in enumerate(np.cov(samples[:, :, 1], rowvar=False))
        ],
    )


if __name__ == "__main__":
    main()
