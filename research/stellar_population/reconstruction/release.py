"""Independent parsing of the historical R22, Pantheon+ and field inputs."""

from dataclasses import dataclass
from decimal import Decimal
import hashlib
from pathlib import Path

from astropy.io import fits
import numpy as np

HERE = Path(__file__).resolve().parent
SUFFIX = "_shoes_ceph_topantheonwt6.0_112221.fits"
INPUTS = {
    "alll" + SUFFIX: "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8",
    "ally" + SUFFIX: "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433",
    "allc" + SUFFIX: "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172",
    "table2.tex": "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4",
    "Table_I.txt": "4d19cff6055352f51e7ecceefc35bc00e0d6cfe90ccbdeabe7205913d88ae2df",
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STATONLY.cov": "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    "r22.txt": "cb075a9089294197178ea49385657839a15554b32b497f15e490782c48589c5e",
    "candidate-order.csv": "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8",
}

GAIN = 0.013016833994011608
BACKGROUND = -19.3843203
SELECT = np.eye(45)[:37]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pinned(directory, name):
    path = directory / name
    with path.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    require(digest == INPUTS[name], f"source mismatch: {name}")
    return path


def table6(pp):
    lines = (
        pinned(pp, "r22.txt")
        .read_text()
        .split("\f")[29]
        .split("Approximations for Distance Parameters")[1]
        .splitlines()
    )
    events, hosts = {}, {}
    for line in lines:
        row = line.split()
        if not row or not row[0].isdigit() or len(row) < 3:
            continue
        require(len(row) == 12 and int(row[0]) == len(events) + 1, "Table 6 row")
        host = {"N0105": "N105A", "N0976": "N976A"}.get(row[1], row[1])
        pair = tuple(map(float, row[-3:-1]))  # Both columns under mu_host (b).
        require(hosts.setdefault(host, pair) == pair, "inconsistent Table 6 host")
        require(row[2] not in events, "repeated supernova")
        events[row[2]] = host
    require((len(events), len(hosts)) == (42, 37), "Table 6 keys")
    return events, hosts


def half_cell(text):
    return float(Decimal(1).scaleb(Decimal(text).as_tuple().exponent) / 2)


@dataclass
class Ladder:
    hosts: tuple
    design: np.ndarray
    value: np.ndarray
    noise: np.ndarray
    star_keys: tuple
    field: np.ndarray
    pattern: np.ndarray
    table6: np.ndarray
    rows: list
    indices: np.ndarray
    events: tuple
    incidence: np.ndarray
    distances: np.ndarray
    half_step: np.ndarray
    photometry: np.ndarray
    matrices: dict


def star_rows(root, hosts, design):
    body = (
        pinned(root, "table2.tex")
        .read_text()
        .split(r"\startdata")[1]
        .split(r"\enddata")[0]
    )
    rows = [list(map(str.strip, line.split("&"))) for line in body.strip().splitlines()]
    require(len(rows) == 3130 and all(len(r) == 11 for r in rows), "Table 2 rows")
    stars = [(r[0], r[3]) for r in rows if r[0] in hosts]
    require(len(stars) == len(set(stars)) == 2150, "Table 2 host and ID")
    np.testing.assert_array_equal(
        design[:2150, :37], np.array([h for h, _ in stars])[:, None] == hosts
    )
    require(not design[2150:, :37].any(), "unexpected host column")
    p = design[:2150, 41]
    for k, (host, star) in enumerate(stars):
        text = rows[k][4]
        require((host, star) == (rows[k][0], rows[k][3]), "interleaved stars")
        # Include half a float32 cell in the released log-period.
        lo, hi = (
            10
            ** (
                1
                + (p[k] + float(np.nextafter(np.float32(p[k]), np.float32(target)))) / 2
            )
            for target in (-np.inf, np.inf)
        )
        require(
            lo <= float(text) + half_cell(text) and hi >= float(text) - half_cell(text),
            "period mismatch",
        )

    field = {}
    for line in pinned(root, "Table_I.txt").read_text().splitlines():
        row = line.split()
        if row and row[-1] == "0.4":
            require(len(row) == 11 and row[0] not in field, "duplicate field")
            field[row[0]] = float(row[2])
    anchors = {"N4258", "MW", "LMC", "SMC", "M31"}
    require(set(field) == set(hosts) | anchors, "field keys")
    active = {h for h in field if field[h] < -8.31085}
    require(len(active) == 28 and not (active & anchors), "field selection")
    # Sakstein et al. Table II, second crossings. Interpolate in solar mass.
    knots = (4.21, 4.52, 4.45, 4.34, 4.18, 4.00, 3.81, 3.67, 3.58)
    power = np.zeros(len(design))
    for i, (host, _) in enumerate(stars):
        mass = 10 ** (0.7705 + 0.2754 * p[i])
        require(5 <= mass <= 13, "mass outside response grid")
        if host in active:
            k = min(int(mass), 12)
            power[i] = 0.65 + (k + 1 - mass) * knots[k - 5] + (mass - k) * knots[k - 4]
    require(np.count_nonzero(power) == 1555, "responding star count")
    return tuple(stars), np.array([field[h] for h in hosts]), power


def released_matrices(pp):
    matrices = {}
    for tag in ("STATONLY", "STAT+SYS"):
        with pinned(pp, f"Pantheon+SH0ES_{tag}.cov").open("rb") as stream:
            require(next(stream).strip() == b"1701", "covariance header")
            matrix = np.loadtxt(stream).reshape(1701, 1701)
        require(np.isfinite(matrix).all(), "covariance values")
        printed = np.rint(matrix * 1e8).astype(np.int64)
        np.testing.assert_array_equal(printed / 1e8, matrix)
        # Both raw files have the same nonzero antisymmetric component.
        skew = printed - printed.T
        np.testing.assert_array_equal(
            np.bincount(abs(skew).ravel()), [2892623, 418, 300, 60]
        )
        if tag == "STATONLY":
            first_skew = skew
        else:
            np.testing.assert_array_equal(skew, first_skew)
        matrices[tag] = (matrix + matrix.T) / 2
    return matrices


def read(r22, pp):
    events, table = table6(pp)
    hosts = tuple(sorted(table))
    design, y, noise = (
        np.asarray(fits.getdata(pinned(r22, name + SUFFIX)), dtype=float)
        for name in ("alll", "ally", "allc")
    )
    require(
        design.shape == (47, 3492)
        and y.shape == (3492,)
        and noise.shape == (3492, 3492),
        "FITS dimensions",
    )
    require(np.array_equal(noise, noise.T), "FITS covariance symmetry")
    # Identify all equations loading either SN parameter before taking a submatrix.
    keep = (design[42] == 0) & (design[46] == 0)
    np.testing.assert_array_equal(np.where(keep)[0], np.r_[0:3130, 3207:3215])
    x = np.delete(design[:, keep], [42, 46], axis=0).T
    keys, field, pattern = star_rows(r22, hosts, x)
    raw = pinned(pp, "Pantheon+SH0ES.dat").read_text().splitlines()
    columns = raw[0].split()
    require(len(columns) == len(set(columns)), "duplicate column")
    rows = [dict(zip(columns, line.split(), strict=True)) for line in raw[1:]]
    require(
        len(rows) == 1701 and all(row["IS_CALIBRATOR"] in {"0", "1"} for row in rows),
        "Pantheon+ rows",
    )
    indices = np.array([i for i, row in enumerate(rows) if row["IS_CALIBRATOR"] == "1"])
    event_ids, centres, mag = [], {}, []
    for i in indices:
        row = rows[i]
        event = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}.get(
            row["CID"], row["CID"]
        )
        event_ids.append(event)
        host = events[event]
        d = row["CEPH_DIST"]
        require(centres.setdefault(host, d) == d, "inconsistent CEPH_DIST")
        mag.append(float(row["m_b_corr"]))
    require(
        len(indices) == 77
        and set(event_ids) == set(events)
        and set(centres) == set(table),
        "calibrator coverage",
    )
    a = (np.array([events[e] for e in event_ids])[:, None] == hosts).astype(float)
    return Ladder(
        hosts,
        x,
        y[keep],
        noise[np.ix_(keep, keep)],
        keys,
        field,
        pattern,
        np.array([table[h] for h in hosts]),
        rows,
        indices,
        tuple(event_ids),
        a,
        np.array([float(centres[h]) for h in hosts]),
        np.array([half_cell(centres[h]) for h in hosts]),
        np.array(mag),
        released_matrices(pp),
    )


def permutation():
    path = pinned(HERE.parents[1] / "pantheon_axes", "candidate-order.csv")
    pairs = np.loadtxt(path, delimiter=",", skiprows=1, dtype=int)
    np.testing.assert_array_equal(pairs[:, 0], np.arange(1701))
    np.testing.assert_array_equal(np.sort(pairs[:, 1]), np.arange(1701))
    return pairs[:, 1]
