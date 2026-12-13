"""Verify the NGC 1365 VLT line table and compare its two oxygen diagnostics."""

import argparse
import csv
from dataclasses import dataclass
from hashlib import sha256
from math import cos, dist, log10, radians, sqrt
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
DATA = HERE / "nebula/data"
LINES = "21724bf8c37607e7871e8f83eda9a57153e8ac5b9a9b80aa2b222ad7dea9d1d2"
OFFSETS = "aa3d9598204bc99e46b9848cf6134674868d027894f96e7c00b19e73b2f406e5"
PAPER = "98d7ed188bb003d24602a161980778f2bf904cb75698133db1cd898e2b5d7fc9"
IDS = range(3, 18)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked(path, expected):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == expected, f"source mismatch: {path.name}")
    return data


@dataclass(frozen=True)
class Spectrum:
    ratios: tuple
    widths: tuple

    def along(self, t):
        return tuple(
            v + t * d * s
            for v, d, s in zip(self.ratios, self.widths, (1, 1, -1, -1, 1), strict=True)
        )


def read():
    lines = csv.reader(checked(DATA / "lines.csv", LINES).decode().splitlines())
    next(lines)
    flux = {}
    for i, (name, key, *values) in zip(IDS, lines, strict=True):
        require((name, key) == (f"slit_{i}", str(i)), "wrong slit")
        v = tuple(map(int, values))
        flux[i] = Spectrum(v[:5], v[5:])
    offsets = csv.reader(checked(DATA / "offsets.csv", OFFSETS).decode().splitlines())
    next(offsets)
    return flux, {int(i): (int(x), int(y)) for i, x, y in offsets}


def verify_sources(directory):
    flux, offsets = read()
    rows = (directory / "ngc1365_all.tsv").read_text().splitlines()
    require("#Name: J/A+A/441/981/ngc1365" in rows, "wrong line table")
    start = next(i for i, s in enumerate(rows) if s.startswith("recno\tHIIregion\t"))
    keys = rows[start].split("\t")
    require(len(keys) == len(set(keys)), "repeated VizieR column")
    found = {}
    for s in rows[start + 3 :]:
        if not s.strip() or s.startswith("#"):
            continue
        row = dict(zip(keys, s.split("\t"), strict=True))
        number = int(row["HIIregion"])
        require(number not in found, "duplicate VLT slit")
        values = tuple(
            int(row[f"{kind}{n}"])
            for kind in ("F", "e_F")
            for n in (3727, 4959, 5007, 6563, 6583)
        )
        found[number] = Spectrum(values[:5], values[5:])
    require(found == flux, "VLT line ratio or quoted error differs")
    pdf = checked(directory / "bresolin2005.pdf", PAPER)
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-", "-"], input=pdf
    ).decode()
    table = (
        text.split("Table 3. H", 1)[1]
        .split("NGC 1365\n", 1)[1]
        .split("NGC 2903\n", 1)[0]
    )
    matches = re.findall(
        r"^ *(\d{2}) +(-?\d+) +(-?\d+) +\d+ ", table.replace("−", "-"), re.M
    )
    require(
        len(matches) == 15
        and {int(n): (int(x), int(y)) for n, x, y in matches} == offsets,
        "VLT slit positions differ",
    )


def diagnose(values):
    a, b, c, d, e = values
    require(min(values) > 0, "positive fluxes required")
    x = log10((a + b + c) / 100)
    z = 9.265 - x * (0.33 + x * (0.202 + x * (0.207 + 0.333 * x)))
    u = log10((c / 100) / (e / d))
    require(-1 < u < 1.9, "outside the O3N2 range")
    direct = 8.73 - 0.32 * u
    if not 8.4 <= z <= 9.3:
        return z, direct, None
    t = z - 9
    via = 8.7820 + t * (0.9893 - t * (0.1341 + 0.4843 * t))
    return z, direct, via - direct


def gap(spectrum, t):
    result = diagnose(spectrum.along(t))[2]
    require(result is not None, "outside the cubic fit range")
    return result


def extremal(flux):
    lower, upper = gap(flux[8], 1), gap(flux[17], -1)
    h = (lower - upper) / 2
    require(0.06526593 < h < 0.06526594, "wrong minimax residual")
    for n, s in flux.items():
        if n == 9:
            require(diagnose(s.ratios)[2] is None, "slit 9 passed the guard")
            continue
        t = 1 if n in (4, 8) else -1 if n in (7, 17) else 0
        require(abs(gap(s, t) - (lower + upper) / 2) <= h + 1e-12, "infeasible corner")
        require(gap(s, 2.5052831) < 0.126924775 < gap(s, -2.5052831), "wrong bracket")
    left, right = 2.5052829, 2.5052831
    for _ in range(25):
        mid = (left + right) / 2
        if gap(flux[8], mid) > gap(flux[17], -mid):
            left = mid
        else:
            right = mid
    return h, (lower + upper) / 2, (left + right) / 2


def match_regions(r22):
    from conversion import PSTAR
    from regions import n1365_transfer

    flux, offsets = read()
    model = n1365_transfer(r22)
    center = model.geometry
    radii = [star.r_kpc for star in model.stars]
    for region in model.regions:
        xy = (
            3600 * (region.ra_deg - center.ra0_deg) * cos(radians(center.dec0_deg)),
            3600 * (region.dec_deg - center.dec0_deg),
        )
        (sep, i), (next_sep, _) = sorted(
            (dist(xy, offset), i) for i, offset in offsets.items()
        )[:2]
        if sep >= 5 or next_sep <= 10:
            continue
        r = region.r_kpc
        z, direct, g = diagnose(flux[i].ratios)
        inside = min(radii) <= r <= max(radii)
        difference = None
        if inside:
            t = float(model.t_at(r))
            require(-0.5 < t < 0.66, "stellar profile outside interpolation range")
            p = sum(float(k) * t**j for j, k in enumerate(PSTAR))
            difference = direct - p
        yield region.name, i, sep, next_sep, r, z - region.z94, direct, g, difference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sources", type=Path, help="Bresolin VizieR TSV and original arXiv PDF"
    )
    parser.add_argument(
        "--r22", type=Path, help="also match H16 and the conditional R22 profile"
    )
    args = parser.parse_args()
    if args.sources:
        verify_sources(args.sources)
    flux, _ = read()
    print("slit, Z94, direct PP04, converted minus direct (dex)")
    for i, s in flux.items():
        z, d, g = diagnose(s.ratios)
        print(
            i, round(z, 6), round(d, 6), round(g, 6) if g is not None else "outside fit"
        )
    h, offset, width = extremal(flux)
    print(
        f"half-width {h:.10f}, offset {offset:.10f} dex, critical multiplier {width:.9f}"
    )
    if args.r22:
        matches = list(match_regions(args.r22))
        print(
            "H16, slit, two nearest distances (arcsec), r (kpc), Z94 difference, direct PP04, gap, direct minus profile (dex)"
        )
        for row in matches:
            print(*[round(v, 6) if isinstance(v, float) else v for v in row])
        delta = [r[-1] for r in matches if r[-1] is not None]
        require(len(matches) == 6 and len(delta) == 5, "unexpected coverage")
        print(
            f"mean {sum(delta) / 5:.6f}, RMS {sqrt(sum(d * d for d in delta) / 5):.6f} dex"
        )


if __name__ == "__main__":
    main()
