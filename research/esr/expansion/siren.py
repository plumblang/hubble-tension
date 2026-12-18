"""Fixed-sky GW170817 posterior recycling with a normalized host-conditioned distance kernel."""

import csv
import re

import numpy as np
from scipy.special import ndtr
from scipy.interpolate import CubicSpline

from observations import C, options, write, fetch
from search import PANELS, Study
from validation import results, PROBES

BASE = "https://dcc.ligo.org/public/0150/P1800061/011/"
PINS = [
    (
        BASE,
        "low_spin_PhenomPNRT_posterior_samples.dat.gz",
        "c641b776bc4a65fc101d84989b8f12597d2936031219c65d69a5c824d69c464a",
    ),
    (
        BASE,
        "high_spin_PhenomPNRT_posterior_samples.dat.gz",
        "619c3469e23a3fb324bc6f2cf12229c15cac907e424c2fc4f134294cdca4bb2c",
    ),
]
HEADER = "costheta_jn luminosity_distance_Mpc m1_detector_frame_Msun m2_detector_frame_Msun lambda1 lambda2 spin1 spin2 costilt1 costilt2"
SHAPE = (3952, 9117)
LO, HI = 0.0, 0.04


def draws(args):
    import gzip

    for index, (url, name, sha) in enumerate(PINS):
        if args.offline and not (args.cache / name).is_file():
            raise FileNotFoundError(name)
        fetch(args.cache, url, name, sha)
        with gzip.open(args.cache / name, "rt") as f:
            if f.readline().strip() != HEADER:
                raise ValueError("siren axes")
            data = np.loadtxt(f)
        if (
            data.shape != (SHAPE[index], 10)
            or not np.isfinite(data).all()
            or data[:, 1].min() <= 0
            or abs(data[:, 0]).max() > 1
        ):
            raise ValueError("strain release")
        yield name.split("_")[0], data


def host(module):
    def get(label):
        hit = re.findall(
            r"gw170817_group_" + label + r": siren.\w+ = (\d+) \+- (\d+) km/s", module
        )
        if len(hit) != 1:
            raise ValueError("velocity module")
        return tuple(map(float, hit[0]))

    return (*get("recession"), *get("flow"))


def likelihood(z, measurements):
    v, s, u, t = measurements
    total = s * s + t * t
    d = v - C * z
    # Product of two Gaussians integrated over the same latent flow velocity,
    # uniform on [-1000,1000]. Do not multiply by the velocity posterior again.
    mean = (t * t * d + s * s * u) / total
    width = s * t / np.sqrt(total)
    box = ndtr((1000 - mean) / width) - ndtr((-1000 - mean) / width)
    return np.exp(-0.5 * (d - u) ** 2 / total) * box


def curve(fit, z, linear=False):
    if linear:
        return C / fit.theta[0] * z, np.full_like(z, C / fit.theta[0])
    r, area = fit.model.evaluate(z, fit.theta)
    return C / fit.theta[0] * (1 + z) * area, C / fit.theta[0] * (area + (1 + z) * r)


def kernel(fit, measurements, linear, n):
    z = np.linspace(LO, HI, n)
    distance, grad = curve(fit, z, linear)
    if np.min(grad) <= 0:
        raise ValueError("ambiguous distance")
    h = likelihood(z, measurements)
    peak = (measurements[0] - measurements[2]) / C
    central = curve(fit, np.array([peak]), linear)[0][0]
    # Contrast two explicit conditional redshift distributions for the host.
    # The strain-only PE prior pi_PE(D) proportional to D^2 must be divided out.
    pz = np.trapezoid(h, z)
    pv = np.trapezoid(h * distance**2 * grad, z)
    inv = CubicSpline(distance, z, extrapolate=False)
    jac = inv.derivative()

    def importance(samples, volume):
        if not (min(samples) > distance[0] and max(samples) < distance[-1]):
            raise ValueError("outside redshift support")
        hz = likelihood(inv(samples), measurements)
        weights = hz / pv if volume else hz * jac(samples) / (samples**2 * pz)
        if min(weights) < 0 or max(weights) <= 0:
            raise ValueError("importance support")
        return weights

    return central, importance


def main():
    args = options()
    study = Study(args)
    velocities = host(study.lib.module("std.astronomy.sirens.gw170817"))
    if velocities != (3327, 72, 310, 150):
        raise ValueError("host velocities")
    files = dict(draws(args))
    ranks = []
    for spin, x in files.items():
        d = x[:, 1]
        ranks.append(
            [
                spin,
                len(d),
                *np.quantile(d, [0.05, 0.5, 0.95]),
                *np.quantile(x[:, 0], [0.05, 0.5, 0.95]),
            ]
        )
    write(args.out / "siren_draws.csv", "spin n D05 D50 D95 cos05 cos50 cos95", ranks)
    witnesses = []
    with (args.out / "forecast_points.csv").open() as source:
        bounds = [r for r in csv.DictReader(source) if r["observable"] == "DL_Mpc"]
    rows = []
    for name in ("des", "des_step", "pp", "pp_ceph"):
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(args.out, name, panel)}
        for linear, volume in ((False, False), (False, True), (True, False)):
            reference = kernel(fits["lcdm"], velocities, linear, 1025)[1]
            for key, fit in fits.items():
                if (name != "des" or linear or volume) and key not in PROBES:
                    continue
                center, K = kernel(fit, velocities, linear, 1025)
                _, test = kernel(fit, velocities, linear, 513)
                for spin, x in files.items():
                    d = x[:, 1]
                    w = K(d, volume)
                    diff = abs(test(d, volume).mean() / w.mean() - 1)
                    if diff > 1e-7:
                        raise ValueError("host-to-distance inverse")
                    ref = reference(d, volume)
                    den = ref.mean()
                    ratio = w.mean() / den
                    # Paired release draws. This is only iid Monte Carlo sensitivity.
                    err = 2 * (w / w.mean() - ref / den).std(ddof=1) / np.sqrt(len(d))
                    effective = w.sum() ** 2 / (w @ w)
                    rows.append(
                        [
                            name,
                            key,
                            spin,
                            int(linear),
                            int(volume),
                            center,
                            1e6 * w.mean(),
                            ratio,
                            -2 * np.log(ratio),
                            err,
                            effective,
                            diff,
                        ]
                    )
        for row in bounds:
            if row["panel"] != name:
                continue
            fit = fits[row["model"]]
            theta = np.array(
                [float(row["h"])]
                + [float(row[f"p{i}"]) for i in range(1, len(fit.theta))]
            )
            new = panel.result(fit.model, theta)
            if new.chi > fit.chi + int(row["budget"]) + 1e-5:
                raise ValueError("host budget")
            center, calc = kernel(new, velocities, False, 1025)
            if abs(center - float(row["value"])) > 1e-6:
                raise ValueError("host distance mismatch")
            ref = kernel(fits["lcdm"], velocities, False, 1025)[1]
            for spin, x in files.items():
                ratio = calc(x[:, 1], False).mean() / ref(x[:, 1], False).mean()
                witnesses.append(
                    [
                        name,
                        fit.model.label,
                        spin,
                        row["budget"],
                        row["edge"],
                        new.chi - fit.chi,
                        center,
                        ratio,
                        -2 * np.log(ratio),
                    ]
                )
        print(name, flush=True)
    if len(witnesses) != 112:
        raise ValueError("missing siren stress fits")
    write(
        args.out / "siren_edges.csv",
        "panel model spin budget edge cost D_Mpc relative_weight minus2ln_ratio",
        witnesses,
    )
    write(
        args.out / "siren.csv",
        "panel model spin linear volume Dhost_Mpc scaled_mean relative_weight minus2ln_ratio paired_iid_se effective_draws interpolation_change",
        rows,
    )


if __name__ == "__main__":
    main()
