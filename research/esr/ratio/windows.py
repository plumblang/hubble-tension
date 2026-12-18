"""Stress the single-redshift approximation with the actual Fig. 4 number densities.

This is a test of a class of linear, positive responses to radial dilation.
It is not the DR2 reconstruction, survey pair window or a mock-based transfer.
"""

import csv
from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from releases import (
    FOCUS,
    HIGH,
    LOW,
    MODELS,
    PRIOR,
    fig4,
    options,
    paper,
    prior,
    require,
    write,
)


def moment_extrema(z, dilation, mean):
    """Extrema over ALL non-negative discrete weights with this first moment."""
    j, k = np.where(z <= mean)[0], np.where(z > mean)[0]
    if len(j) * len(k) == 0:
        raise ValueError("unbracketed effective redshift")
    f = (mean - z[j, None]) / (z[k] - z[j, None])
    vals = dilation[j, None] * (1 - f) + dilation[k] * f
    return np.array([vals.min(), vals.max()])


def tilt(z, w, mean):
    def p(t):
        y = w * np.exp(t * (z - mean))
        return y / y.sum()

    return p(brentq(lambda t: p(t) @ (z - mean), -100.0, 100.0))


@dataclass
class Trace:
    name: str
    zeff: float
    z: np.ndarray
    raw: np.ndarray
    matched: np.ndarray
    fid: np.ndarray
    fid0: float

    def response(self, r, central):
        a = r / self.fid * (self.fid0 / central)
        return np.r_[
            self.raw @ a,
            self.matched @ a,
            moment_extrema(self.z, a, self.zeff),
            a.min(),
            a.max(),
        ]


def traces(args):
    distributions = fig4(args)
    require(paper(args, "2503.14742v3", [5]), ["10000", "6000", "0.706", "1.484"])
    require(paper(args, "2608.27830v2", [4, 8]), ["1.2", "2.1", "3600", "1.490"])
    # These are coordinates for approximating a survey response only.
    coords = MODELS["lcdm"]
    theta = np.array([70.0, 0.315])
    for tag, a, b, eff, power, inputs in (
        ("LRG2", 0.6, 0.8, LOW, 10000.0, [("LRG", 1.0)]),
        ("QSO", 0.8, 2.1, HIGH, 6000.0, [("QSO", 1.0)]),
        ("EQ2", 1.4, 1.6, 1.49, 3600.0, [("ELG_LOPnotqso", 1.2), ("QSO", 2.1)]),
    ):
        z = a + 0.005 + 0.01 * np.arange(round((b - a) * 100))
        weighted, shot, counts = np.zeros((3, len(z)))
        for label, bias in inputs:

            def n(kind, label=label, z=z):
                x, y = distributions[label + "_nz_" + kind + ".txt"]
                return np.interp(z, x, y)

            raw = n("raw")
            weighted += bias * raw
            shot += bias**2 * raw
            counts += bias * n("corrected")
        neff = weighted**2 / shot
        r, I = coords.evaluate(z, theta)
        w = r * I**2 * (counts / (1 + neff * power)) ** 2
        w /= w.sum()
        yield Trace(
            tag, eff, z, w, tilt(z, w, eff), r, coords.evaluate([eff], theta)[0].item()
        )


def run(args):
    samples = list(traces(args))
    profiles = []
    for t in samples:
        print(t.name, "proxy mean", t.raw @ t.z, "target", t.zeff)
        for z, w, m in zip(t.z, t.raw, t.matched, strict=True):
            profiles.append([t.name, t.zeff, z, w, m])
    write(args.out / "weights.csv", "tracer z_eff z proxy matched", profiles)
    with (PRIOR / "age_matches.csv").open() as f:
        passing = {(row["panel"], row["model"]) for row in csv.DictReader(f)}
    if len(passing) != 383:
        raise ValueError("training fit selection")
    records = []
    for panel in ("des", "des_step"):
        for k, point in prior(panel).items():
            fits = (panel, k) in passing
            predictions = []
            for t in samples:
                v = point.values(np.r_[t.zeff, t.z])[0]
                predictions.append((v[0], t.response(v[1:], v[0])))
            low, a = predictions[0]
            for t, (high, b) in zip(samples[1:], predictions[1:], strict=True):
                r = high / low
                kernels = r * b / a[[0, 1, 3, 2, 5, 4]]
                if k in FOCUS:
                    print(
                        panel,
                        k,
                        t.name,
                        "max matched-moment shift",
                        max(abs(kernels[2:4] - r)),
                    )
                records.append(
                    [
                        panel,
                        k,
                        int(fits),
                        t.name,
                        r,
                        *kernels,
                        point.ratio(),
                        r / point.ratio(),
                        kernels[1] / point.ratio(),
                    ]
                )
    write(
        args.out / "window.csv",
        "panel model pass high R_native proxy matched mean_min mean_max grid_min grid_max R_target conversion matched_conversion",
        records,
    )


if __name__ == "__main__":
    run(options())
