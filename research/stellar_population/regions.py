"""Compare H16 H II radii with a conditional R22 stellar coordinate.

Only H16 region data, R22 Table 2 positions, and the previously checked
abundance loadings enter. No Cepheid brightness or fit outcome is read.
"""

import argparse
import csv
from dataclasses import dataclass
import hashlib
import math
from pathlib import Path
from collections import defaultdict
import sys

import numpy as np
from scipy.optimize import least_squares

from conversion import XUNIT, alternative

HERE = Path(__file__).resolve().parent
H16 = HERE / "data/h16_regions.csv"
LOADINGS = HERE / "loadings.csv"
R22_TABLE = "table2.tex"
HASHES = {
    H16: "c7ffe1eda6c322faddcae96e3785dd49cc5a7eaaa5d9881ca4c8e4f633ea5772",
    LOADINGS: "bab3be76d6926087a8eb14358a500eccfe316d1a9ad81facbad5fbe98b91cf10",
    R22_TABLE: "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4",
}
SEVEN = ("N1365", "N3370", "N3982", "N4038", "N4536", "N4639", "N5584")
H16_FIELDS = ("host", "name", "ra_hms", "dec_dms", "r_kpc", "z94", "e_z94")
SUMMARY_FIELDS = ("host", "h16_z3", "h16_slope", "h16_slope_error", "h16_flag")
H16_SCIENCE_SHA = "5279b318e2868c60dda2591303f2cb99427f909cfdd6f748e65b581f8d7fe9c1"
H16_SUMMARY_SHA = "5e4b1453c7141a0ee56615f05edb1fcaec0441d91a7f9b7b04cb213c73334a2c"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked(path, expected):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == expected, f"unverified {path}")
    return raw.decode()


def sexagesimal(value, ra=False):
    parts = value.split()
    a, b, c = map(float, parts)
    sign = -1 if parts[0].startswith("-") else 1
    angle = sign * (abs(a) + b / 60 + c / 3600)
    return 15 * angle if ra else angle


def _digest_rows(rows, fields):
    text = "\n".join(sorted("\t".join(row[k] for k in fields) for row in rows)) + "\n"
    return hashlib.sha256(text.encode()).hexdigest()


def verify_h16_source(path):
    """Check a VizieR H16 TSV using science fields, ignoring retrieval metadata."""
    lines = Path(path).read_text().splitlines()

    def section(prefix):
        first = next(i for i, line in enumerate(lines) if line.startswith(prefix))
        fields = lines[first].split("\t")
        end = next(
            (
                i
                for i in range(first + 3, len(lines))
                if lines[i].startswith("#Table\t")
            ),
            len(lines),
        )
        return [
            {k: v.strip() for k, v in zip(fields, line.split("\t"), strict=True)}
            for line in lines[first + 3 : end]
            if line.strip() and not line.startswith("#")
        ]

    regions = section("Gal\tName\tRAJ2000\tDEJ2000\tr\tZ\t")
    source_fields = ("Gal", "Name", "RAJ2000", "DEJ2000", "r", "Z", "e_Z")
    require(
        len(regions) == 187 and _digest_rows(regions, source_fields) == H16_SCIENCE_SHA,
        "H16 source Table 7 science mismatch",
    )
    summary = section("Gal\tZ\te_Z\tdZ/dr\t")
    hosts = {row["Gal"] for row in regions}
    used = [row for row in summary if row["Gal"] in hosts]
    summary_fields = ("Gal", "Z", "dZ/dr", "e_dZ/dr", "Flag")
    require(
        len(used) == 18 and _digest_rows(used, summary_fields) == H16_SUMMARY_SHA,
        "H16 source Table 8 summary mismatch",
    )


@dataclass(frozen=True)
class Region:
    host: str
    name: str
    ra_deg: float
    dec_deg: float
    r_kpc: float
    z94: float
    e_z94: float


@dataclass(frozen=True)
class Star:
    row: int
    host: str
    name: str
    ra_deg: float
    dec_deg: float
    t: float


@dataclass(frozen=True)
class StarSupport:
    row: int
    name: str
    ra_deg: float
    dec_deg: float
    r_kpc: float
    t: float


@dataclass(frozen=True)
class Geometry:
    ra0_deg: float
    dec0_deg: float
    pa_deg: float
    inclination_deg: float
    scale_kpc_per_arcsec: float

    def radius_kpc(self, ra_deg, dec_deg):
        x = (np.asarray(ra_deg) - self.ra0_deg) * 3600 * np.cos(np.deg2rad(dec_deg))
        y = (np.asarray(dec_deg) - self.dec0_deg) * 3600
        pa = math.radians(self.pa_deg)
        q = math.cos(math.radians(self.inclination_deg))
        return self.scale_kpc_per_arcsec * np.hypot(
            x * math.sin(pa) + y * math.cos(pa),
            (x * math.cos(pa) - y * math.sin(pa)) / q,
        )


@dataclass(frozen=True)
class LinearFit:
    at3: float
    slope: float
    rmse: float

    def at(self, radius_kpc):
        return self.at3 + self.slope * (np.asarray(radius_kpc) - 3)


@dataclass(frozen=True)
class N1365Transfer:
    regions: tuple[Region, ...]
    stars: tuple[StarSupport, ...]
    geometry: Geometry
    t_profile: LinearFit

    def t_at(self, radius_kpc):
        return self.t_profile.at(radius_kpc)


def load_h16():
    rows = list(csv.DictReader(checked(H16, HASHES[H16]).splitlines()))
    require(len(rows) == 187, "wrong H16 region count")
    require(tuple(rows[0]) == (*H16_FIELDS, *SUMMARY_FIELDS[1:]), "wrong H16 columns")
    require(
        _digest_rows(rows, H16_FIELDS) == H16_SCIENCE_SHA,
        "H16 Table 7 science rows changed",
    )
    summary = {tuple(row[k] for k in SUMMARY_FIELDS) for row in rows}
    summary_rows = [dict(zip(SUMMARY_FIELDS, item, strict=True)) for item in summary]
    require(
        _digest_rows(summary_rows, SUMMARY_FIELDS) == H16_SUMMARY_SHA,
        "H16 Table 8 summary changed",
    )
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["host"]].append(
            Region(
                row["host"],
                row["name"],
                sexagesimal(row["ra_hms"], True),
                sexagesimal(row["dec_dms"]),
                float(row["r_kpc"]),
                float(row["z94"]),
                float(row["e_z94"]),
            )
        )
    host_summary = {
        host: (
            float(z3),
            float(slope) if slope else math.nan,
            float(error) if error else math.nan,
            flag,
        )
        for host, z3, slope, error, flag in summary
    }
    require(len(grouped) == 18 and len(host_summary) == 18, "wrong H16 host set")
    return grouped, host_summary


def load_r22_stars(r22_inputs):
    """Return the 2,593 R22 stars and verified conditional cubic coordinate."""
    path = Path(r22_inputs) / R22_TABLE
    source = checked(path, HASHES[R22_TABLE])
    lines = source.split(r"\startdata")[1].splitlines()[1:2594]
    require(len(lines) == 2593, "wrong R22 Table 2 slice")
    loadings = list(csv.DictReader(checked(LOADINGS, HASHES[LOADINGS]).splitlines()))
    require(len(loadings) == 2593, "wrong loading count")
    base = np.array([int(row["base"]) for row in loadings])
    step = np.array([int(row["step"]) for row in loadings])
    latent = alternative(base, step)  # exact checks of both five-decimal cells
    grouped = defaultdict(list)
    for i, (line, row, t_int) in enumerate(zip(lines, loadings, latent, strict=True)):
        host, ra, dec, name = (item.strip() for item in line.split("&", 4)[:4])
        printed_abundance = float(line.rsplit("&", 2)[1])
        require(row["id"] == f"r{i}" and int(row["row"]) == i, "loading row order")
        require(
            abs((base[i] / 1e5 - 8.69) - printed_abundance) <= 0.00501,
            "Table 2 abundance mismatch",
        )
        grouped[host].append(Star(i, host, name, float(ra), float(dec), t_int / XUNIT))
    require(sum(map(len, grouped.values())) == 2593, "wrong stellar sample")
    return grouped


def _plane(ra, dec, ref_ra, ref_dec):
    ratio = math.cos(math.radians(dec)) / math.cos(math.radians(ref_dec))
    return (
        (ra - ref_ra) * 3600 * math.cos(math.radians(dec)),
        (dec - ref_dec) * 3600,
        ratio,
    )


def _radius(xy, v):
    pa, s, q = v[2], math.exp(v[3]), math.exp(-v[4])
    d = xy[:, :2].copy()
    d[:, 0] -= v[0] * xy[:, 2]
    d[:, 1] -= v[1]
    u = d[:, 0] * math.sin(pa) + d[:, 1] * math.cos(pa)
    w = d[:, 0] * math.cos(pa) - d[:, 1] * math.sin(pa)
    return s * np.hypot(u, w / q)


def _fit_candidates(regions, reference, dense=False):
    ref_ra, ref_dec = reference
    xy = np.array([_plane(r.ra_deg, r.dec_deg, ref_ra, ref_dec) for r in regions])
    rr = np.array([r.r_kpc for r in regions])
    pos = xy[:, :2]
    span = max(np.ptp(pos[:, 0]), np.ptp(pos[:, 1]), 20)
    med = np.median(pos, axis=0)
    scale = np.median(rr / np.maximum(np.linalg.norm(pos - med, axis=1), 1))
    low = np.array(
        [
            xy[:, 0].min() - 2 * span,
            xy[:, 1].min() - 2 * span,
            -4 * math.pi,
            math.log(0.001),
            0,
        ]
    )
    high = np.array(
        [
            xy[:, 0].max() + 2 * span,
            xy[:, 1].max() + 2 * span,
            4 * math.pi,
            math.log(10),
            math.log(10),
        ]
    )
    seeds = []
    x, y = pos.T
    design = np.column_stack((x * x, 2 * x * y, y * y, x, y, np.ones(len(x))))
    coeff = np.linalg.lstsq(design, rr * rr, rcond=None)[0]
    metric = np.array(((coeff[0], coeff[1]), (coeff[1], coeff[2])))
    eig, vec = np.linalg.eigh(metric)
    if eig[0] > 0:
        ctr = np.linalg.solve(metric, -0.5 * coeff[3:5])
        pa = math.atan2(vec[0, 0], vec[1, 0])
        seeds.append(
            np.array(
                (
                    ctr[0],
                    ctr[1],
                    pa,
                    math.log(math.sqrt(eig[0])),
                    math.log(math.sqrt(eig[1] / eig[0])),
                )
            )
        )
    for q in (0.2, 0.35, 0.5, 0.65, 0.8, 0.95) if dense else (0.35, 0.65, 0.95):
        for pa in np.linspace(0, math.pi, 12 if dense else 6, endpoint=False):
            seeds.append(
                np.array((med[0], med[1], pa, math.log(scale * q), -math.log(q)))
            )
    candidates = []
    for seed in seeds:
        seed = np.minimum(np.maximum(seed, low + 1e-8), high - 1e-8)
        fit = least_squares(
            lambda v: _radius(xy, v) - rr,
            seed,
            bounds=(low, high),
            max_nfev=1000,
            xtol=1e-11,
            ftol=1e-11,
            gtol=1e-11,
        )
        v = fit.x
        geo = Geometry(
            ref_ra + v[0] / (3600 * math.cos(math.radians(ref_dec))),
            ref_dec + v[1] / 3600,
            math.degrees(v[2]) % 180,
            math.degrees(math.acos(math.exp(-v[4]))),
            math.exp(v[3]),
        )
        candidates.append((math.sqrt(np.mean(fit.fun * fit.fun)), geo))
    return sorted(candidates, key=lambda pair: pair[0])


def fit_geometry(regions, reference=None):
    """Fit the effective H16 radius ellipse; five geometric parameters."""
    if reference is None:
        reference = (
            np.mean([r.ra_deg for r in regions]),
            np.mean([r.dec_deg for r in regions]),
        )
    return _fit_candidates(regions, reference)[0][1]


def linefit(radii, values):
    design = np.column_stack((np.ones(len(radii)), np.asarray(radii) - 3))
    coefficients = np.linalg.lstsq(design, values, rcond=None)[0]
    residual = np.asarray(values) - design @ coefficients
    return LinearFit(*coefficients, math.sqrt(np.mean(residual * residual)))


def n1365_transfer(r22_inputs):
    """H16 N1365 regions and R22 stars on the specified fixed-center geometry.

    The scale is fitted only to the 11 H16 radii. The returned linear t(r)
    is then fitted to the 46 R22 stellar positions and conditional t cells.
    """
    regions = tuple(load_h16()[0]["N1365"])
    stars = load_r22_stars(r22_inputs)["N1365"]
    base = Geometry(
        sexagesimal("03 33 36.4", True), sexagesimal("-36 08 25"), 32, 44, 1
    )
    raw_radius = np.array([base.radius_kpc(r.ra_deg, r.dec_deg) for r in regions])
    observed = np.array([r.r_kpc for r in regions])
    scale = float(raw_radius @ observed / (raw_radius @ raw_radius))
    geo = Geometry(base.ra0_deg, base.dec0_deg, 32, 44, scale)
    support = tuple(
        StarSupport(
            s.row,
            s.name,
            s.ra_deg,
            s.dec_deg,
            float(geo.radius_kpc(s.ra_deg, s.dec_deg)),
            s.t,
        )
        for s in stars
    )
    fit = linefit([s.r_kpc for s in support], [s.t for s in support])
    return N1365Transfer(regions, support, geo, fit)


def n1448_aliases(regions, stars):
    """Distinct near-exact radius ellipses with different stellar predictions."""
    reference = (
        np.mean([r.ra_deg for r in regions]),
        np.mean([r.dec_deg for r in regions]),
    )
    distinct = []
    for rmse, geo in _fit_candidates(regions, reference, dense=True):
        if rmse >= 0.01 or any(
            abs(geo.pa_deg - old.pa_deg) < 1
            and abs(geo.inclination_deg - old.inclination_deg) < 2
            for old, _ in distinct
        ):
            continue
        star_r = [geo.radius_kpc(s.ra_deg, s.dec_deg) for s in stars]
        distinct.append((geo, linefit(star_r, [s.t for s in stars])))
    require(len(distinct) == 2, "unexpected N1448 geometry aliases")
    return sorted(distinct, key=lambda pair: pair[0].pa_deg)


def diagnostics(r22_inputs):
    regions, summaries = load_h16()
    stars = load_r22_stars(r22_inputs)
    output = []
    for host in sorted(regions):
        hii, star = regions[host], stars.get(host, [])
        if len(hii) < 6 or len(star) < 5:
            continue
        geo = fit_geometry(hii)
        r = np.array([q.r_kpc for q in hii])
        fitted = geo.radius_kpc([q.ra_deg for q in hii], [q.dec_deg for q in hii])
        star_r = geo.radius_kpc([q.ra_deg for q in star], [q.dec_deg for q in star])
        t = np.array([q.t for q in star])
        tfit = linefit(star_r, t)
        early = [q for q in hii if not q.name.startswith("N")]
        zfit = linefit([q.r_kpc for q in early], [q.z94 for q in early])
        distinct = list({(q.ra_deg, q.dec_deg, q.r_kpc): q for q in hii}.values())
        loo = math.nan
        if len(distinct) >= 6:
            ref = (np.mean([q.ra_deg for q in hii]), np.mean([q.dec_deg for q in hii]))
            errors = []
            for i, held in enumerate(distinct):
                train = distinct[:i] + distinct[i + 1 :]
                trial = fit_geometry(train, ref)
                errors.append(
                    float(trial.radius_kpc(held.ra_deg, held.dec_deg) - held.r_kpc)
                )
            loo = math.sqrt(np.mean(np.square(errors)))
        published = summaries[host]
        output.append(
            dict(
                host=host,
                n_hii=len(hii),
                n_early=len(early),
                n_unique=len(distinct),
                n_star=len(star),
                geom_rmse_kpc=math.sqrt(np.mean((fitted - r) ** 2)),
                loo_geom_rmse_kpc=loo,
                pa_deg=geo.pa_deg,
                inclination_deg=geo.inclination_deg,
                ra0_deg=geo.ra0_deg,
                dec0_deg=geo.dec0_deg,
                scale_kpc_per_arcsec=geo.scale_kpc_per_arcsec,
                hii_r_min_kpc=min(r),
                hii_r_max_kpc=max(r),
                star_r_min_kpc=min(star_r),
                star_r_max_kpc=max(star_r),
                n_star_in_hii_range=int(
                    ((star_r >= min(r)) & (star_r <= max(r))).sum()
                ),
                t_at3=tfit.at3,
                t_slope=tfit.slope,
                t_rmse_dex=tfit.rmse,
                h16_z3=published[0],
                h16_slope=published[1],
                h16_slope_error=published[2],
                h16_flag=published[3],
                hii_ols_z3=zfit.at3,
                hii_ols_slope=zfit.slope,
                hii_ols_rmse=zfit.rmse,
                offset_hii_minus_t=zfit.at3 - tfit.at3,
                loo_host_t_rmse_dex=math.nan,
            )
        )
    require(len(output) == 15, "unexpected all-host diagnostic set")
    by_host = {row["host"]: row for row in output}
    require(
        set(SEVEN)
        == {
            row["host"]
            for row in output
            if row["host"] != "N4258" and row["n_unique"] >= 9 and not row["h16_flag"]
        },
        "changed seven-host selection",
    )
    for host in SEVEN:
        row = by_host[host]
        offset = float(
            np.median([by_host[h]["offset_hii_minus_t"] for h in SEVEN if h != host])
        )
        geo = Geometry(
            row["ra0_deg"],
            row["dec0_deg"],
            row["pa_deg"],
            row["inclination_deg"],
            row["scale_kpc_per_arcsec"],
        )
        star = stars[host]
        radii = geo.radius_kpc([s.ra_deg for s in star], [s.dec_deg for s in star])
        predicted = row["hii_ols_z3"] + row["hii_ols_slope"] * (radii - 3) - offset
        residual = predicted - np.array([s.t for s in star])
        row["loo_host_t_rmse_dex"] = math.sqrt(np.mean(residual * residual))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "r22_inputs", type=Path, help="directory containing pinned Table 2"
    )
    parser.add_argument(
        "--h16-source", type=Path, help="optional original VizieR TSV check"
    )
    args = parser.parse_args()
    if args.h16_source:
        verify_h16_source(args.h16_source)
    rows = diagnostics(args.r22_inputs)
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
