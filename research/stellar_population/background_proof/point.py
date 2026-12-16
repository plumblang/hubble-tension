"""Bind the submitted supporting planes to locked inputs using rationals and Arb balls."""

import csv
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re

from flint import arb as R, arb_mat as Balls, fmpq as Q, fmpq_mat as Mat

HERE = Path(__file__).resolve().parent
PLANES = HERE.parent / "background"
LOCK = "a0fb07014cbe2afb076dbd1d8c3bc6aa712dd980e5011f733ea102366223d8c8"
LIMITS = "35a82478fbbaaa78a924e3c98f67df90f6a7ebf4300e3c48daa0d802cb70edd1"
LIB = dict(
    positional="24204d4e9d17e39ac924bb3a424870a46651a9617283088f66d5efd5ea558bea",
    mapped="d5fb43124471db167bbce04141566da244742204044f2a1208f42ff546eb5175",
)
CAL = dict(
    positional=("-19.2488845401", "0.00090635267135", "0.04511842"),
    mapped=("-19.2536665606", "0.00088519525365", "0.04219305"),
)
CMB = ("0.01041027", "0.02223208", "0.14207901")
ACOUSTIC = (
    ("6.6209942e-12", "1.24442058e-10", "-1.19287532e-09"),
    ("1.24442058e-10", "2.13441666e-8", "-9.40008323e-8"),
    ("-1.19287532e-09", "-9.40008323e-8", "1.48841714e-6"),
)
THETA = (
    "0.0104102693761",
    "0.002994150913",
    "0.672512",
    "-0.03771310251",
    "0.02223208",
    "0.010601193032",
    "0.14207901",
)
PIVOTS = dict(
    positional=(
        "0.690259680141",
        "0.138646557202",
        "-19.384320057",
        "2.64701465",
        "1.23606678",
        "-19.38432004",
    ),
    mapped=(
        "0.690259037502",
        "0.138647913756",
        "-19.38511633",
        "2.63492849",
        "1.26600725",
        "-19.38511631",
    ),
)
WITNESSES = dict(
    positional=(
        "0.69025967659151",
        "0.02256618368218",
        "0.13864655788849",
        "-19.38432009",
        "0.0451184949",
    ),
    mapped=(
        "0.69025903395463",
        "0.02256643593513",
        "0.13864791444222",
        "-19.38511636",
        "0.0421931262",
    ),
)


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique(items):
    require(len(dict(items)) == len(items), "duplicate key")
    return dict(items)


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def pin(directory, sha, name="lock.json"):
    path = directory / name
    require(digest(path) == sha, f"changed {name}")
    obj = read(path)
    for section in ("modules", "artifacts"):
        for row in obj[section].values():
            f = directory / row["path"]
            require(
                f.stat().st_size == row["byte_length"] and digest(f) == row["sha256"],
                f"changed input {f.name}",
            )
    return obj


def q(x):
    a = Fraction(x)
    return Q(a.numerator, a.denominator)


def column(values):
    return Mat([[x] for x in values])


def dense(rows):
    return Mat([[q(x) for x in row] for row in rows])


def positive(s):
    n = s.nrows()
    require(n == s.ncols() and s == s.transpose(), "covariance symmetry")
    for j in range(n):
        # Exact Sylvester criterion, including the last pivot.
        require(
            Mat([[s[k, jdx] for jdx in range(j + 1)] for k in range(j + 1)]).det() > 0,
            "covariance is not positive definite",
        )
    return s


def table(path):
    with path.open(newline="") as stream:
        return list(csv.reader(stream))


def axes(data, stem, suffix):
    path = data / (stem + suffix + "axes.json")
    items = read(path)["items"]
    means = read(
        data
        / (
            stem
            + suffix
            + (
                "table"
                if suffix == "."
                else "mean"
                if stem == "pantheon_calibrator"
                else "means"
            )
            + ".json"
        )
    )
    labels = [item["id"] for item in items]
    require(
        len(set(labels)) == len(items)
        and digest(path) == means["axis_manifest_sha256"]
        and labels == [row["label"] for row in means["rows"]],
        "axis identity",
    )
    return items, [row["values"]["value"] for row in means["rows"]]


def acoustic(std):
    data = std / "data"
    items, mean = axes(data, "early_cmb", ".")
    require(
        [item["role"] for item in items]
        == ["early.theta_star", "cosmo.omega_b", "early.omega_bc"]
        and all(item["unit"] == "1" for item in items)
        and tuple(mean) == CMB,
        "early axis",
    )
    cov = read(data / "early_cmb.cov.json")
    require(
        cov["labels"] == [r["id"] for r in items]
        and cov["axis_manifest_sha256"] == digest(data / "early_cmb.axes.json"),
        "early covariance labels",
    )
    S = positive(dense(cov["entries"]))
    require(S == dense(ACOUSTIC), "different acoustic coefficients")
    module = (std / "cosmology/lcdm.plumb").read_text()
    affine = module.split("def early_lcdm_theta_linear(h, b, bc) =")[1].split("\n\n")[0]
    text = re.sub(r"\s+", "", affine)
    require(
        text
        == "0.0104102693761+0.002994150913*(h-0.672512)-0.03771310251*(b-0.02223208)+0.010601193032*(bc-0.14207901)",
        "affine map",
    )
    u, ah, h0, ab, b0, ac, c0 = map(q, THETA)
    # Invert the whole three-dimensional affine model, then select rows.
    jac = Mat([[ah, ab, ac], [0, 1, 0], [0, 0, 1]])
    back = Mat([[1, 0, 0], [0, 0, 1]]) * jac.inv()
    center = column([h0, c0]) + back * (column(map(q, mean)) - column([u, b0, c0]))
    V = positive(back * S * back.transpose())
    require(
        V[0, 0] < q(".00592") ** 2 and V[1, 1] < q(".001221") ** 2,
        "projected dimensions",
    )
    return center, V


@dataclass
class Shape:
    tag: str
    z: list
    y: list
    w: list
    nodes: list
    weights: list
    covariance: list

    @property
    def S(self):
        return dense(self.covariance)

    def validate(self):
        require(
            len(self.z) == len(self.y) == len(self.w) == self.S.nrows() == 20,
            "bin count",
        )
        require(
            len(self.nodes) == len(self.weights) == 8
            and all(q(z) > 0 for z in self.z)
            and all(q(x) > 0 for x in self.weights)
            and all(abs(q(t)) < 1 for t in self.nodes),
            "quadrature",
        )
        require(
            sum(map(q, self.w)) == -1 and sum(abs(q(w)) for w in self.w) < q("1.8"),
            "signed shape contrast",
        )
        positive(self.S)


def shape(std, tag):
    pin(std, LIB[tag])
    pin(PLANES, LOCK, "plumb.lock")
    data = std / "data"
    items, y = axes(data, "pantheon_disjoint", "_")
    bins = table(PLANES / "data" / (tag + "_bins.csv"))
    require(bins[0] == ["id", "z", "mag", "i"], "bin columns")
    z = []
    for i, (a, m, row) in enumerate(zip(items, y, bins[1:], strict=True)):
        require(
            a["role"] == "sn.pantheon_disjoint_mb"
            and a["unit"] == "mag"
            and a["coordinate"] == "z=" + row[1]
            and row == [a["id"], row[1], m, str(i)],
            "shape axis",
        )
        z.append(row[1])
    cal, values = axes(data, "pantheon_calibrator", "_")
    mu, v, _ = CAL[tag]
    require(
        len(cal) == 1
        and cal[0]["role"] == "sn.m_b_pantheon_plus"
        and cal[0]["unit"] == "mag"
        and list(map(q, values)) == [q(mu)]
        and dense(table(data / "pantheon_calibrator_cov.csv")) == Mat([[q(v)]])
        and q(v) > 0,
        "calibration sign or variance",
    )
    program = (PLANES / (tag + ".plumb")).read_text()
    w = [
        s.strip()
        for s in program.split("def w =", 1)[1]
        .split("[", 1)[1]
        .split("]", 1)[0]
        .split(",")
    ]
    for k, target in zip(
        ("h", "m", "plane", "slope_h", "slope_bc", "upper"), PIVOTS[tag], strict=True
    ):
        require(
            re.findall(rf"^def {k} = ([-0-9.]+)$", program, re.M) == [target],
            "plane coefficient",
        )
    quad = (std / "math/quadrature.plumb").read_text()
    pairs = re.findall(r"^  \| n[1-8] => ([-0-9.]+), ([0-9.]+)$", quad, re.M)
    nodes, weights = zip(*pairs, strict=True)
    s = Shape(
        tag,
        z,
        y,
        w,
        list(nodes),
        list(weights),
        table(data / "pantheon_disjoint_cov.csv"),
    )
    s.validate()
    return s


def neutrino():
    pi = R.pi()
    c = R(299792458)
    pc = 648000 * 149597870700 / pi
    H100 = 100000 / (10**6 * pc)
    rho = 3 * H100**2 / (8 * pi * R("6.67430e-11"))
    gamma = (
        8
        * pi**5
        * (R("1.380649e-23") * R("2.7255")) ** 4
        / (15 * R("6.62607015e-34") ** 3 * c**5 * rho)
    )
    light = gamma * 7 / 8 * (R(4) / 11) ** Q(4, 3)
    nu = (light**2 + R("0.000644") ** 2).sqrt()
    lo, hi = R("0.000644024489375"), R("0.000644024489376")
    require(lo < nu < hi, "neutrino conversion")
    return lo.union(hi)


def moduli(shape, h, c, nu):
    scale = 5 / R(10).log()
    require(0 < scale < R("2.18"), "log scale")
    for z in map(R, shape.z):
        f = [(1 + z * (1 + R(t)) / 2) ** 3 - 1 for t in shape.nodes]
        require(all(k > 0 for k in f), "nonpositive redshift")
        d = [h**2 + (c + nu) * k for k in f]
        terms = [
            R(weight) / v.sqrt() for weight, v in zip(shape.weights, d, strict=True)
        ]
        total = sum(terms)
        require(total > 0, "zero distance")
        mod = 25 + scale * (R("2997.92458") * z * (1 + z) * total / 2).log()
        shares = [t / (v * total) for t, v in zip(terms, d, strict=True)]
        yield (
            mod,
            -scale * h * sum(shares),
            -scale / 2 * sum(a * k for a, k in zip(shares, f, strict=True)),
        )


def test_point(s, center, V, nu):
    h, t, Y, a, b, ceiling = map(q, PIVOTS[s.tag])
    delta = column([h, t]) - center
    dual = V.inv() * delta
    r2 = (delta.transpose() * dual)[0, 0]
    require(
        h >= q("0.69") and R(t) + nu > R("0.138") and 0 <= r2 <= 9,
        "outside projected ellipse",
    )
    w = column(map(q, s.w))
    wsw = (w.transpose() * s.S * w)[0, 0]
    height = R(40 * wsw).sqrt()
    slope_h, slope_c = R(0), R(0)
    for wi, y, (m, mh, mc) in zip(
        map(R, s.w), map(R, s.y), moduli(s, R(h), R(t), nu), strict=True
    ):
        height += wi * (m - y)
        slope_h += wi * mh
        slope_c += wi * mc
    require(height < R(Y), "intercept plane below height")
    require(
        abs(slope_h - R(a)) < R("1e-7") and abs(slope_c - R(b)) < R("1e-7"),
        "slope error",
    )
    k = q(".001")
    direction = column([a, b])
    shifted = direction - k * dual
    U = R(Y - (direction.transpose() * delta)[0, 0] + k / 2 * (9 + r2) + q("0.044e-7"))
    U += 3 * R((shifted.transpose() * V * shifted)[0, 0]).sqrt()
    require(U < R(ceiling), "ceiling too low")
    mu, v, L = map(q, CAL[s.tag])
    conservative = mu if s.tag == "positional" else mu - q("1e-10")
    floor = R(conservative - ceiling) - 3 * R(v).sqrt()
    require(floor > R(L), "insufficient margin")
    print(s.tag, "point", height.str(15), slope_h.str(13), slope_c.str(13))
    print(
        "radius squared",
        R(r2).str(15),
        "ceiling",
        U.str(15),
        "outward floor",
        floor.str(14),
    )
    return U, floor


def witness(s, nu):
    h, b, c, M, shift = map(q, WITNESSES[s.tag])
    u, ah, h0, ab, b0, ac, c0 = map(q, THETA)
    theta = u + ah * (h - h0) + ab * (b - b0) + ac * (c - c0)
    e = column([theta, b, c]) - column(map(q, CMB))
    early = (e.transpose() * dense(ACOUSTIC).inv() * e)[0, 0]
    mu, v, L = map(q, CAL[s.tag])
    ladder = (mu - M - shift) ** 2 / v
    shape = Balls(
        [
            [R(y) - m - R(M)]
            for y, (m, _, _) in zip(s.y, moduli(s, R(h), R(c), nu), strict=True)
        ]
    )
    chi = (shape.transpose() * Balls(s.S.inv()) * shape)[0, 0]
    require(early < 9 and ladder < 9 and chi < 40, "three-score witness")
    require(0 < shift - L < q("8e-8"), "loose bracket")
    print(
        "witness ladder, shape, acoustic",
        R(ladder).str(13),
        chi.str(13),
        R(early).str(13),
    )
    return R(ladder), chi, R(early)
