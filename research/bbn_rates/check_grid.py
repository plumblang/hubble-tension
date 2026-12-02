"""Recompute every paper-point PRIMAT chi-square from Pitrou's full source table."""
import argparse
from bisect import bisect_left
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from replay import HERE, read_json

DIGEST = "6e308488cebdc9850b597d969555aa3406ecbb835a06fcb9c00dac83325234a4"
POINTS = {
    "early_dark_energy": ("primat_jhaveri", "primat_poulin"),
    "varying_electron_mass": ("primat_post_bbn_mass",),
    "extra_radiation": ("primat_signed_radiation",),
}


def weights(axis, coordinate):
    i = bisect_left(axis, coordinate)
    if i < len(axis) and axis[i] == coordinate:
        return [(axis[i], 1)]
    if i == 0 or i == len(axis):
        raise ValueError(f"coordinate {coordinate} outside release")
    left, right = axis[i - 1], axis[i]
    w = (coordinate - left) / (right - left)
    return [(left, 1 - w), (right, w)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    args = parser.parse_args()
    data = args.table.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        parser.error("expected the September 2024 PRIMAT table from primat_tools")
    grid = {}
    for line in data.decode().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        baryons, _, dn, _, _, _, mean, sigma = map(Fraction, line.split())
        grid[baryons, dn] = mean, sigma
    baryons_axis, radiation_axis = (sorted(set(axis)) for axis in zip(*grid))
    for idea, names in POINTS.items():
        findings = read_json(HERE / "receipts" / idea / "receipt.json")["body"]["findings"]
        for name in names:
            measures = findings[name]["measures"]
            b = Fraction(measures["at.b.fixed"])
            dn = Fraction(measures.get("at.neff.fixed", "3.044")) - Fraction("3.044")
            mean = sigma = 0
            for x, wx in weights(baryons_axis, b):
                for y, wy in weights(radiation_axis, dn):
                    cell_mean, cell_sigma = grid[x, y]
                    mean += wx * wy * cell_mean
                    sigma += wx * wy * cell_sigma
            chi2 = (mean - Fraction("2.527e-5"))**2 / (sigma**2 + Fraction("3e-7")**2)
            if any(Fraction(measures[f"chi2_min.{side}"]) != chi2 for side in ("lo", "hi")):
                raise ValueError(f"{name} disagrees with released grid")
            print(f"{name:24}  10^5 D/H = {float(mean * 100000):.8f} "
                  f"+- {float(sigma * 100000):.8f}  chi2 = {float(chi2):.6f}")


if __name__ == "__main__":
    main()
