"""Numerical cross-check of the eight fixed-point scores and correlated diagnostic."""

from fractions import Fraction
import hashlib
import json
from math import hypot, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

from release import require

STD_LOCK = "24204d4e9d17e39ac924bb3a424870a46651a9617283088f66d5efd5ea558bea"
MAPPED_LOCK = "d5fb43124471db167bbce04141566da244742204044f2a1208f42ff546eb5175"
FIXED = {
    "little_h": "0.690259611819",
    "b": "0.022566180909",
    "bc": "0.138646568147",
    "M_B": "-19.3843203 mag",
    "delay": "0.25 Gyr",
}
LIMITS = {
    "ladder": 9,
    "sn_shape": 40,
    "bao": 25,
    "early": 9,
    "deuterium": 9,
    "helium": 9,
    "clocks": 25,
    "age": 9,
}


def unique(items):
    obj = dict(items)
    require(len(items) == len(obj), "duplicate JSON key")
    return obj


def load(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


class Inputs:
    def __init__(self, std, *, mapped=False):
        self.std = std
        self.pin = MAPPED_LOCK if mapped else STD_LOCK
        lock = std / "lock.json"
        require(
            hashlib.sha256(lock.read_bytes()).hexdigest() == self.pin,
            "different standard library",
        )
        self.entries = load(lock)["artifacts"]

    def path(self, name):
        key = "data/" + name
        f = self.std / key
        require(
            hashlib.sha256(f.read_bytes()).hexdigest() == self.entries[key]["sha256"],
            f"wrong {name}",
        )
        return f

    def csv(self, name):
        return np.loadtxt(self.path(name + ".csv"), delimiter=",", ndmin=2)

    def sample(self, stem, style="."):
        ax = self.path(stem + style + "axes.json")
        digest = hashlib.sha256(ax.read_bytes()).hexdigest()
        items = load(ax)["items"]
        labels = [r["id"] for r in items]
        tag = style + "table" if style == "." else "_means"
        y = load(self.path(stem + tag + ".json"))
        require(
            y["axis_manifest_sha256"] == digest
            and labels == [r["label"] for r in y["rows"]],
            "mean axis",
        )
        values = np.array([float(Fraction(r["values"]["value"])) for r in y["rows"]])
        if stem == "pantheon_disjoint":
            matrix = self.csv(stem + "_cov")
        else:
            c = load(self.path(stem + style + "cov.json"))
            require(
                c["labels"] == labels and c["axis_manifest_sha256"] == digest,
                "covariance axis",
            )
            matrix = np.array(
                [[float(Fraction(x)) for x in row] for row in c["entries"]]
            )
        require(matrix.shape == (len(values), len(values)), "covariance size")
        np.linalg.cholesky(matrix)
        return items, values, matrix


def redshifts(items):
    return np.array([float(row["coordinate"].removeprefix("z=")) for row in items])


def quadratic(delta, cov):
    residual = np.linalg.solve(np.linalg.cholesky(cov), delta)
    return float(residual @ residual)


C = 299792.458  # km/s
MPC_KM = 1e6 * 648000 / pi * 149597870.7
H100 = 100 / MPC_KM
PHOTON = (
    8
    * pi**5
    * (1.380649e-23 * 2.7255) ** 4
    / (15 * (C * 1000) ** 5 * (6.62607015e-34) ** 3)
)
GAMMA = PHOTON * 8 * pi * 6.67430e-11 / (3 * H100**2)
REL = GAMMA * 7 / 8 * (4 / 11) ** (4 / 3)
NU = hypot(0.000644, REL)


def ruler(b, bc):
    # Direct integral of the sound kernel, independent of the log primitive.
    z = (
        0.1
        + (1 + 428.169 * b**0.256459 * bc**0.616388 + 925.56 * bc**0.751615)
        / bc**0.714129
    )
    k = 3 * b / (4 * GAMMA)
    r = GAMMA + 3.046 * REL
    integral, err = quad(
        lambda a: 1 / sqrt(3 * (1 + k * a) * (r + bc * a)),
        0,
        1 / (1 + z),
        epsabs=1e-14,
        epsrel=1e-13,
    )
    require(err < 1e-13, "drag integral precision")
    return C / 100 * integral


def scores(inp, shift, point=FIXED, *, profile_age=False, integrate=False):
    h, b, bc, mb, delay = (float(point[key].split()[0]) for key in FIXED)
    om = (bc + NU) / h**2
    nodes, weights = roots_legendre(8)
    x = (1 + nodes) / 2

    def e(z):
        return np.sqrt(1 + om * ((1 + z) ** 3 - 1))

    def distances(z):
        if integrate:
            return (
                C
                / (100 * h)
                * np.array(
                    [
                        quad(lambda u: 1 / e(u), 0, zi, epsabs=1e-13, epsrel=1e-13)[0]
                        for zi in z
                    ]
                )
            )
        return C / (100 * h) * z / 2 * ((1 / e(np.outer(z, x))) @ weights)

    axis, means, cov = inp.sample("early_cmb")
    require(
        [a["role"] for a in axis]
        == ["early.theta_star", "cosmo.omega_b", "early.omega_bc"],
        "CMB order",
    )
    theta = (
        0.0104102693761
        + 0.002994150913 * (h - 0.672512)
        - 0.03771310251 * (b - 0.02223208)
        + 0.010601193032 * (bc - 0.14207901)
    )
    out = {"early": quadratic(means - [theta, b, bc], cov)}

    eta0 = 273.754 * b
    eta = eta0 / (1 - 0.007131 * (0.24696 * (eta0 / 6.129) ** 0.039 - 0.245))
    out["deuterium"] = ((2.527e-5 - 2.559e-5 * (eta / 6.129) ** -1.597) / 3e-7) ** 2
    out["helium"] = ((0.2453 - 0.24696 * (eta / 6.129) ** 0.039) / 0.0034) ** 2
    age = (weights @ (x**2 / np.sqrt(om + (1 - om) * x**6))) / (
        H100 * h * 365.25 * 86400 * 1e9
    )
    # The reported witness uses zero shift. The 0.23 Gyr bound is separate.
    adjustment = 0.23 if profile_age else 0.0
    out["age"] = float((max(0, abs(age - delay - 13.61) - adjustment) / 0.25) ** 2)
    axis, means, cov = inp.sample("cc_moresco15", "_")
    out["clocks"] = quadratic(means - 100 * h * e(redshifts(axis)), cov)
    axis, means, cov = inp.sample("desi_dr2_bao")
    z = redshifts(axis)
    dm = distances(z)
    dh = C / (100 * h * e(z))
    options = {
        "bao.d_m_over_r_d": dm,
        "bao.d_h_over_r_d": dh,
        "bao.d_v_over_r_d": np.cbrt(z * dm**2 * dh),
    }
    obs = np.array([options[row["role"]][i] for i, row in enumerate(axis)])
    out["bao"] = quadratic(means - obs / ruler(b, bc), cov)
    axis, means, cov = inp.sample("pantheon_disjoint", "_")
    z = redshifts(axis)
    shape = means - (mb + 25 + 5 * np.log10(distances(z) * (1 + z)))
    out["sn_shape"] = quadratic(shape, cov)
    label = load(inp.path("pantheon_calibrator_mean.json"))["rows"][0]
    require(label["label"] == "calibrator_mb", "wrong calibration")
    ladder = float(label["values"]["value"]) - mb - shift
    var = inp.csv("pantheon_calibrator_cov")
    cross = inp.csv("pantheon_calibrator_shape_cross")
    out["ladder"] = quadratic(np.array([ladder]), var)
    joint = quadratic(np.r_[ladder, shape], np.block([[var, cross], [cross.T, cov]]))
    out["global_joint"] = joint + sum(
        v for k, v in out.items() if k not in {"sn_shape", "ladder"}
    )
    return out
