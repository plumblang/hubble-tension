"""Conditional radial structure of two released stellar abundance assignments."""

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import io
import math
from pathlib import Path
import re
import subprocess

import conversion as cv
from scipy.optimize import linprog


if not __debug__:
    raise RuntimeError("Run without -O so the release checks are active.")

HERE = Path(__file__).parent
GEOMETRY = {
    "N5643": (218.170790, -44.174392, 89.0, 33.0),
    "N4258": (184.73958333, 47.30388889, 150.0, 67.0),
}
OLD_GRID = (
    0,
    -120,
    -123,
    -151,
    -156,
    -171,
    -149,
    43,
    -168,
    -127,
    -89,
    -67,
    -51,
    -139,
    -109,
    -98,
    -115,
    -111,
    -117,
)
SOURCE_DIGESTS = {
    "yuan4258-coordinate-period.tsv": (
        "ID\tPer\tRAJ2000\tDEJ2000",
        669,
        "6ef9de2eccae8c3183e68d4a8894fc11c137efba8dd2009f11a00c85b2823d2a",
    ),
    "h15-selected.tsv": (
        "Star\tPer\tRAJ2000\tDEJ2000",
        309,
        "a8c6d610255e8c14d5178518d02864df379bf6e3788e562fb4ef83e0092a2d5a",
    ),
    "h16-selected.tsv": (
        "Gal\tID\tRAJ2000\tDEJ2000\tZ\tPer",
        2200,
        "734124786c8bc2897cd2b1d5456b0824b8ebd2a0fd92699e12c17c582b9302b0",
    ),
}
FAUSNAUGH_SHA256 = "0129a697159c4d544614310dfa80c6c975f3d96e162b1b789c2c1548dc66a4ee"


@dataclass(frozen=True)
class Star:
    row: int
    host: str
    name: str
    ra_text: str
    dec_text: str
    period_text: str
    printed_oh: str
    base: int
    step: int
    t_nano: int

    @property
    def ra(self):
        return float(self.ra_text)

    @property
    def dec(self):
        return float(self.dec_text)

    @property
    def t(self):
        return self.t_nano / 10**9


def stars(r22):
    reconstructed = cv.reconstruction(r22)
    source = (r22 / "table2.tex").read_text()
    lines = (
        source.split(r"\startdata", 1)[1].split(r"\enddata", 1)[0].strip().splitlines()
    )
    assert len(lines) == 3130
    selected = []
    for i, line in enumerate(lines[:2593]):
        fields = [part.strip() for part in line.removesuffix(r"\\").split("&")]
        if fields[0] not in GEOMETRY:
            continue
        record = reconstructed[i]
        assert record[:2] == [f"r{i}", i]
        selected.append(
            Star(
                i,
                fields[0],
                fields[3],
                fields[1],
                fields[2],
                fields[4],
                fields[9],
                record[3],
                record[4],
                record[6],
            )
        )
    assert [s.row for s in selected if s.host == "N5643"] == list(range(1657, 1908))
    assert [s.row for s in selected if s.host == "N4258"] == list(range(2150, 2593))
    return selected


def radius(ra, dec, geometry):
    ra0, dec0, pa, inc = geometry
    x = 3600 * (ra - ra0) * math.cos(math.radians(dec))
    y = 3600 * (dec - dec0)
    angle = math.radians(pa)
    major = x * math.sin(angle) + y * math.cos(angle)
    minor = x * math.cos(angle) - y * math.sin(angle)
    return math.hypot(major, minor / math.cos(math.radians(inc)))


def star_radius(star, geometry=None):
    return radius(star.ra, star.dec, geometry or GEOMETRY[star.host])


def released_oh(star):
    return star.base / 10**5 - 8.69


def fit(group, geometry=None, value=None):
    rr = [star_radius(s, geometry) for s in group]
    tt = [value(s) if value else s.t for s in group]
    xbar, ybar = sum(rr) / len(rr), sum(tt) / len(tt)
    slope = sum((x - xbar) * (y - ybar) for x, y in zip(rr, tt, strict=True)) / sum(
        (x - xbar) ** 2 for x in rr
    )
    intercept = ybar - slope * xbar
    residuals = [y - intercept - slope * x for x, y in zip(rr, tt, strict=True)]
    rms = math.sqrt(sum(e * e for e in residuals) / len(rr))
    return intercept, slope, residuals, rms


def half_unit(text):
    return 0.5 * 10 ** -len(text.partition(".")[2])


def corner_bracket(star, geometry):
    da, dd = half_unit(star.ra_text), half_unit(star.dec_text)
    corners = [
        (star.ra + sa * da, star.dec + sd * dd) for sa in (-1, 1) for sd in (-1, 1)
    ]
    return min(corners, key=lambda p: radius(*p, geometry)), max(
        corners, key=lambda p: radius(*p, geometry)
    )


def inverse(poly, value):
    a, b, c, d = map(float, poly)

    def evaluate(t):
        return ((d * t + c) * t + b) * t + a

    lo, hi = -0.49, 0.49
    assert evaluate(lo) < value < evaluate(hi)
    for _ in range(60):
        mid = (lo + hi) / 2
        if evaluate(mid) < value:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def pair_interval(star):
    mean, pp = star.base / 10**5, (star.base + star.step) / 10**5
    low = max(inverse(cv.MSTAR, mean - 0.000005), inverse(cv.PSTAR, pp - 0.000005))
    high = min(inverse(cv.MSTAR, mean + 0.000005), inverse(cv.PSTAR, pp + 0.000005))
    assert high > low
    return low, high


def exact_cell_margin(star, t):
    errors = (
        cv.evaluate(cv.MSTAR, t) - F(star.base, 10**5),
        cv.evaluate(cv.PSTAR, t) - F(star.base + star.step, 10**5),
    )
    return min(F(1, 200000) - abs(error) for error in errors), max(map(abs, errors))


def n5643_witness(group):
    geometry = GEOMETRY["N5643"]
    intercept, slope = F("0.46856"), F("-0.00324021")
    cell_margins, t_margins, displacements = [], [], []
    for star in group:
        low_point, high_point = corner_bracket(star, geometry)
        rlow, rhigh = radius(*low_point, geometry), radius(*high_point, geometry)
        cell_low, cell_high = pair_interval(star)
        left = max(cell_low, float(intercept) + float(slope) * rhigh)
        right = min(cell_high, float(intercept) + float(slope) * rlow)
        assert right - left > 1e-8, star.row
        t = F(round((left + right) * 5e11), 10**12)
        margin, _ = exact_cell_margin(star, t)
        assert margin > 0, star.row
        target = float((t - intercept) / slope)
        assert rlow < target < rhigh, star.row
        low, high = low_point, high_point
        for _ in range(60):
            mid = ((low[0] + high[0]) / 2, (low[1] + high[1]) / 2)
            if radius(*mid, geometry) < target:
                low = mid
            else:
                high = mid
        point = ((low[0] + high[0]) / 2, (low[1] + high[1]) / 2)
        assert abs(point[0] - star.ra) < half_unit(star.ra_text)
        assert abs(point[1] - star.dec) < half_unit(star.dec_text)
        cell_margins.append(float(margin))
        t_margins.append(min(target - rlow, rhigh - target) * abs(float(slope)))
        displacements.append(separation(star.ra, star.dec, *point))
    return min(cell_margins), min(t_margins), max(displacements)


def radial_slack(group):
    """Minimize extra cell half-width over an enlarged coordinate-radius envelope."""
    intervals = []
    for star in group:
        center = star_radius(star)
        allowance = rounding_bound(star, GEOMETRY[star.host])
        rlow, rhigh = max(0, center - allowance), center + allowance
        tlo, thi = pair_interval(star)
        intervals.append((rlow, rhigh, tlo, thi))
    solutions = []
    for increasing in (False, True):
        inequalities, limits = [], []
        for rlow, rhigh, tlo, thi in intervals:
            low, high = (rlow, rhigh) if increasing else (rhigh, rlow)
            inequalities.extend(((1, low, -1), (-1, -high, -1)))
            limits.extend((thi, -tlo))
        solution = linprog(
            (0, 0, 1),
            A_ub=inequalities,
            b_ub=limits,
            bounds=((None, None), (0, None) if increasing else (None, 0), (0, None)),
            method="highs",
            options={
                "primal_feasibility_tolerance": 1e-9,
                "dual_feasibility_tolerance": 1e-9,
            },
        )
        assert solution.success, solution.message
        solutions.append(solution.x)
    return min(solutions, key=lambda x: x[2])


def old_grid_witness(group):
    assert [s.row for s in group] == list(range(2574, 2593))
    phase, step = F("-0.010920048"), F("0.000997773")
    margins, errors, differences = [], [], []
    for star, index in zip(group, OLD_GRID, strict=True):
        t = phase + step * index
        margin, error = exact_cell_margin(star, t)
        assert margin > 0, star.row
        margins.append(float(margin))
        errors.append(float(error))
        differences.append(abs(float(t) - star.t))
    return min(margins), max(errors), max(differences)


def separation(ra1, dec1, ra2, dec2):
    return 3600 * math.hypot((ra1 - ra2) * math.cos(math.radians(dec1)), dec1 - dec2)


def rounding_bound(star, geometry):
    ra0, _, _, inc = geometry
    dra, ddec = half_unit(star.ra_text), half_unit(star.dec_text)
    sinmax = math.sin(math.radians(abs(star.dec) + ddec))
    delta = sinmax * math.radians(ddec)
    dx = 3600 * (
        dra * (math.cos(math.radians(star.dec)) + delta) + abs(star.ra - ra0) * delta
    )
    return math.hypot(dx, 3600 * ddec) / math.cos(math.radians(inc))


def csv_content(group):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        (
            "row",
            "host",
            "id",
            "ra_deg",
            "dec_deg",
            "period_d",
            "printed_oh_dex",
            "base_grid",
            "step_grid",
            "latent_nano",
            "radius_arcsec",
        )
    )
    for star in group:
        writer.writerow(
            (
                star.row,
                star.host,
                star.name,
                star.ra_text,
                star.dec_text,
                star.period_text,
                star.printed_oh,
                star.base,
                star.step,
                star.t_nano,
                f"{star_radius(star):.8f}",
            )
        )
    return stream.getvalue()


def vizier_rows(path):
    header, count, expected = SOURCE_DIGESTS[path.name]
    lines = path.read_text().splitlines()
    start = lines.index(header)
    fields = header.split("\t")
    records = []
    for line in lines[start + 3 :]:
        if line.startswith("#Table"):
            break
        if line.startswith("#") or not line.strip():
            continue
        values = tuple(value.strip() for value in line.split("\t"))
        assert len(values) == len(fields)
        records.append(values)
    body = (
        "\n".join([header] + ["\t".join(values) for values in sorted(records)]) + "\n"
    )
    assert len(records) == count and len(set(records)) == count
    assert hashlib.sha256(body.encode()).hexdigest() == expected, path.name
    return [dict(zip(fields, values, strict=True)) for values in records]


def source_matches(group, directory):
    yuan = vizier_rows(directory / "yuan4258-coordinate-period.tsv")
    h15 = {r["Star"]: r for r in vizier_rows(directory / "h15-selected.tsv")}
    h16 = {
        r["ID"]: r
        for r in vizier_rows(directory / "h16-selected.tsv")
        if r["Gal"] == "N4258"
    }
    pdf = directory / "fausnaugh2015.pdf"
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == FAUSNAUGH_SHA256
    text = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    table = text.split("Table 1. NGC 4258 Cepheids", 1)[1].split("Table 2.", 1)[0]
    found = re.findall(
        r"^\s*(10|37)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+\+?(\d+\.\d+)", table, re.MULTILINE
    )
    assert len(found) == 2
    f15 = {"F" + n: (float(per), float(ra), float(dec)) for n, per, ra, dec in found}
    assert set(f15) == {"F10", "F37"}

    modern = group[:424]
    matched = []
    for star in modern:
        near = min(
            yuan,
            key=lambda y: separation(
                star.ra, star.dec, float(y["RAJ2000"]), float(y["DEJ2000"])
            ),
        )
        gap = separation(
            star.ra, star.dec, float(near["RAJ2000"]), float(near["DEJ2000"])
        )
        assert (
            gap < 0.025
            and abs(float(near["Per"]) / float(star.period_text) - 1) < 0.002
        )
        matched.append((near["ID"], gap))
    assert len({name for name, _ in matched}) == 424

    c_stars = group[424:441]
    assert len(c_stars) == 17 and all(star.name.startswith("C") for star in c_stars)
    for star in c_stars:
        old = h15[star.name]
        assert (
            separation(star.ra, star.dec, float(old["RAJ2000"]), float(old["DEJ2000"]))
            < 0.0001
        )
        assert abs(float(old["Per"]) / float(star.period_text) - 1) < 0.01
    previous = []
    for star in group[424:]:
        if star.name not in h16:
            continue
        old = h16[star.name]
        gap = separation(
            star.ra, star.dec, float(old["RAJ2000"]), float(old["DEJ2000"])
        )
        assert (
            gap < 0.03 and abs(float(old["Per"]) / float(star.period_text) - 1) < 0.01
        )
        previous.append((star, float(old["Z"])))
    assert len(previous) == 17
    zs = [z for _, z in previous]
    ts = [star.t for star, _ in previous]
    zbar, tbar = sum(zs) / len(zs), sum(ts) / len(ts)
    z_slope = sum((z - zbar) * (t - tbar) for z, t in zip(zs, ts, strict=True)) / sum(
        (z - zbar) ** 2 for z in zs
    )
    z_intercept = tbar - z_slope * zbar
    z_rms = math.sqrt(
        sum((t - z_intercept - z_slope * z) ** 2 for z, t in zip(zs, ts, strict=True))
        / len(zs)
    )
    f_gaps = []
    for star in group[-2:]:
        per, ra, dec = f15[star.name]
        gap = separation(star.ra, star.dec, ra, dec)
        assert gap < 0.3 and abs(per / float(star.period_text) - 1) < 0.002
        f_gaps.append(gap)
    print(
        f"Source matches: Yuan {len(matched)} unique (max {max(g for _, g in matched):.6f} arcsec); Hoffmann/Macri {len(c_stars)} exact positions; Hoffmann 2016 {len(previous)} old abundance rows; Fausnaugh F37/F10 {f_gaps[0]:.6f}/{f_gaps[1]:.6f} arcsec"
    )
    print(
        f"Hoffmann 2016 assigned Z94 versus conditional t: intercept={z_intercept:.6f}; slope={z_slope:.6f}; RMS={z_rms:.9f} (n={len(zs)})"
    )


def report(group):
    n5643 = [s for s in group if s.host == "N5643"]
    n4258 = [s for s in group if s.host == "N4258"]
    for label, sample in (
        ("N5643", n5643),
        ("N4258 first423", n4258[:423]),
        ("N4258 last19", n4258[424:]),
        ("N4258 all443", n4258),
    ):
        a, b, residuals, rms = fit(sample)
        print(
            f"{label}: n={len(sample)} t={a:.11f}{b:+.11f}r; RMS={rms:.9f}; max={max(map(abs, residuals)):.9f}"
        )
    za, zb, _, zrms = fit(n4258[:423], value=released_oh)
    _, _, _, old_rms = fit(n4258[424:], value=released_oh)
    old_residuals = [released_oh(s) - za - zb * star_radius(s) for s in n4258[424:]]
    print(
        f"N4258 released FITS abundance grid: first423 RMS={zrms:.9f} dex; final19 own-line RMS={old_rms:.9f} dex; final19 first-line residual={min(old_residuals):+.9f} to {max(old_residuals):+.9f} dex"
    )
    a, b, _, _ = fit(n4258[:423])
    outliers = [s.t - a - b * star_radius(s) for s in n4258[423:]]
    print(
        f"N4258 B3341403: residual={outliers[0]:+.9f}; final19 residual range={min(outliers[1:]):+.9f} to {max(outliers[1:]):+.9f}; equivalent radius shift={min(outliers[1:]) / abs(b):.2f} to {max(outliers[1:]) / abs(b):.2f} arcsec"
    )
    old, new = n4258[435], n4258[352]
    assert (old.row, old.name, new.row, new.name) == (2585, "C051", 2502, "C1196694")
    gap = separation(old.ra, old.dec, new.ra, new.dec)
    difference = abs(old.t - new.t)
    bound = abs(b) * gap / math.cos(math.radians(67))
    print(
        f"C051/C1196694: separation={gap:.6f} arcsec; |delta t|={difference:.9f}; tangent-plane fixed-slope any-PA bound={bound:.9f}"
    )
    print(
        f"Rounding bounds in t: N5643 <= {max(rounding_bound(s, GEOMETRY[s.host]) for s in n5643) * abs(fit(n5643)[1]):.9f}; N4258 <= {max(rounding_bound(s, GEOMETRY[s.host]) for s in n4258) * abs(b):.9f}"
    )
    print(
        "Necessary common extra t half-width for either slope sign after output-cell and coordinate rounding (relaxed radius envelope): "
        + "; ".join(
            f"{label} {radial_slack(sample)[2]:.9f}"
            for label, sample in (
                ("N5643", n5643),
                ("N4258 first423", n4258[:423]),
                ("N4258 all443", n4258),
            )
        )
    )
    m, tgap, shift = n5643_witness(n5643)
    print(
        f"N5643 pair-cell witness: 251/251; minimum output-cell margin={m:.9g} dex; minimum radial-t margin={tgap:.9g}; maximum coordinate shift={shift:.6f} arcsec"
    )
    m, e, delta = old_grid_witness(n4258[424:])
    print(
        f"N4258 final19 rational grid: 19/19; minimum output-cell margin={m:.9g} dex; maximum output error={e:.9g} dex; maximum difference from conversion.py latent={delta:.9g}"
    )
    for inc in (67.0, 72.0):
        geometry = (184.7395833333333, 47.30397222222222, 150.0, inc)
        _, _, _, rms = fit(n4258[:423], geometry)
        print(f"Yuan center/PA, inclination {inc:.0f}: first423 RMS={rms:.9f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "r22",
        type=Path,
        help="directory containing the pinned R22 Table 2 and FITS images",
    )
    parser.add_argument(
        "--sources",
        type=Path,
        help="optional downloaded Yuan, Hoffmann/Macri and Fausnaugh source files",
    )
    parser.add_argument("--write", action="store_true", help="regenerate radii.csv")
    args = parser.parse_args()
    group = stars(args.r22)
    content = csv_content(group)
    if args.write:
        (HERE / "radii.csv").write_text(content)
    else:
        assert content == (HERE / "radii.csv").read_text(), (
            "radii.csv differs from pinned R22 replay"
        )
    report(group)
    if args.sources:
        source_matches([s for s in group if s.host == "N4258"], args.sources)


if __name__ == "__main__":
    main()
