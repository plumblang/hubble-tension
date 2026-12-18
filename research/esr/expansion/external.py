"""Independent code paths for conditional checks outside the model score."""

import numpy as np
from scipy.optimize import brentq, lsq_linear

from observations import options, write, C, K
from search import Study
from archive import runs
from stacks import BASELINE, inputs, load, cuts, windows, prediction
from validation import PROBES

# Loubser (2025) Eq. 6, in order. The correlation coefficients describe the
# three published measurements, whose total errors the author combines.
LOUBSER = np.array(
    [
        [0.30, 0.55, 0.46, 88.48, 0.57, 12.32],
        [0.55, 0.78, 0.67, 119.45, 6.39, 16.64],
        [0.78, 1.0, 0.83, 108.28, 10.07, 15.08],
    ]
)
CORR = np.array([[1, 0.932, 0.830], [0.932, 1, 0.776], [0.830, 0.776, 1]])
VANDELS = [(1.14, 1.36, 0.7), (1.18, 1.34, 0.6)]


def disks(lib):
    for row in lib.data("megamaser_2020_disks.table.json")["rows"]:
        yield (
            row["label"],
            [
                float(row["values"][v])
                for v in ("distance_lo", "distance_hi", "velocity", "velocity_sigma")
            ],
        )


def angular(r, z):
    return C / r.theta[0] * r.model.evaluate(np.atleast_1d(z), r.theta)[1][0] / (1 + z)


def masers(r, sample):
    grid = np.linspace(0, 0.1, 101)
    t, area = r.model.evaluate(grid, r.theta)
    if min(t * (1 + grid) - area) <= 0:
        raise ValueError("angular distance branch")
    for name, (low, high, v, sigma) in sample:
        central = angular(r, v / C)
        contact = np.clip(central, low + 1e-6, high - 1e-6)
        z = brentq(lambda z: angular(r, z) - contact, 0, 0.10, xtol=1e-14)
        delta = C * z - v
        yield [
            name,
            low,
            high,
            v,
            sigma,
            central,
            z,
            angular(r, z),
            delta,
            delta / np.hypot(sigma, 250),
        ]


def chronometers(r):
    lo, hi, z, y, stat, syst = LOUBSER.T
    sigma = np.hypot(stat, syst)
    cov = CORR * sigma[:, None] * sigma
    central = r.theta[0] / r.model.evaluate(z, r.theta)[0]
    # End-to-end slope sensitivity only. The original uses a piecewise
    # fit to median Dn4000, with different redshift weights.
    finite = (
        K
        * (hi - lo)
        / (1 + z)
        / np.array(
            [
                r.model.elapsed(r.theta, lower, upper)
                for lower, upper in zip(lo, hi, strict=True)
            ]
        )
    )
    for label, H in [("published_z", central), ("endpoint_slope", finite)]:
        d = H - y
        yield [label, *H, d @ np.linalg.solve(cov, d), sum((d / sigma) ** 2)]


def clock_box(lib, cc):
    t = lib.data("cc_moresco15_means.json")["rows"]
    from fractions import Fraction

    B = np.array(
        [[float(Fraction(r["values"][key])) for key in ("imf", "sps")] for r in t]
    )
    cov = cc.cov - B @ B.T
    if np.max(abs(cov - np.diag(np.diag(cov)))) > 1e-8:
        raise ValueError("clock budget")
    err = np.sqrt(np.diag(cov))

    def evaluate(r):
        obs = (cc.y - r.theta[0] / r.model.evaluate(cc.z, r.theta)[0]) / err
        fit = lsq_linear(B / err[:, None], obs, bounds=(-1, 1), tol=1e-13)
        return [r.clocks, obs @ obs, fit.fun @ fit.fun, *fit.x]

    return evaluate


def main():
    a = options()
    study = Study(a)
    inputs(a)
    data = load(a.cache, BASELINE)
    selected = data[cuts(data)]
    group, _, _, u, v = windows(selected)[-1]
    if group != 0:
        raise ValueError("unpooled")
    age = (u - v) @ selected.t
    unc = np.linalg.norm((u - v) * selected.dt)
    sample = list(disks(study.lib))
    bound = clock_box(study.lib, study.cc)
    records = []
    flows = []
    ages = []
    alt = []
    cc = []
    for point in runs(study):
        tag = point.tag
        if tag != "restricted" and not (
            point.group in ("des", "des_step", "pp")
            and point.result.model.label in PROBES
        ):
            continue
        r = point.result
        hosts = list(masers(r, sample))
        records.extend([[tag, *row] for row in hosts])
        costs = np.array([row[-1] ** 2 for row in hosts])
        flows.append(
            [tag, costs[:5].sum(), costs.sum(), max(abs(row[-1]) for row in hosts[:5])]
        )
        ages.extend([[tag, *row] for row in chronometers(r)])
        dt = (u - v) @ prediction(r, selected.z)
        diag = [dt, age, unc, ((dt - age) / unc) ** 2]
        for lo, hi, y in VANDELS:
            m = r.model.elapsed(r.theta, lo, hi)
            diag.extend([m, (m - y) ** 2 / 0.13])
        alt.append([tag, *diag])
        cc.append([tag, *bound(r)])
    write(
        a.out / "masers.csv",
        "tag host lo hi velocity sigma DA_at_v z_witness DA_at_witness delta_v signed_shift",
        records,
    )
    write(a.out / "flows.csv", "tag chi2_five chi2_six max_shift_five", flows)
    write(
        a.out / "loubser.csv",
        "tag case H046 H067 H083 correlated_chi2 diagonal_chi2",
        ages,
    )
    write(
        a.out / "intervals.csv",
        "tag predicted measured width chi2 vandels_high chi2_high vandels_low chi2_low",
        alt,
    )
    write(a.out / "bounded.csv", "tag gaussian_chi2 stat_chi2 bounded_chi2 imf sps", cc)


if __name__ == "__main__":
    main()
