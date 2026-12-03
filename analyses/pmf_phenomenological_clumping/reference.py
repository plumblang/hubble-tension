#!/usr/bin/env python3
"""Check the Jedamzik–Pogosian Table I point and Appendix A M1 density moments."""
import argparse
import csv
import json
from fractions import Fraction as Q
from math import asinh, fsum, isclose, log10, sqrt
from pathlib import Path


def m1_zones(clumping):
    d1, d2, f2 = Q(1, 10), Q(1), Q(1, 3)
    # Solve first and second moments after removing the mean-density zone.
    remaining = 1 - f2
    mean = (1 - f2 * d2) / remaining
    second_moment = (1 + clumping - f2 * d2**2) / remaining
    d3 = (second_moment - d1 * mean) / (mean - d1)
    f3 = remaining * (mean - d1) / (d3 - d1)
    return (remaining - f3, f2, f3), (d1, d2, d3)


def profile_magnitude(std_data, distance):
    axes = json.loads((std_data / "pantheon_disjoint_axes.json").read_text())["items"]
    rows = json.loads((std_data / "pantheon_disjoint_means.json").read_text())["rows"]
    with (std_data / "pantheon_disjoint_cov.csv").open() as handle:
        covariance = [list(map(float, row)) for row in csv.reader(handle)]
    assert [axis["id"] for axis in axes] == [row["label"] for row in rows]
    n = len(rows)

    # Compute L Lᵀ = C, then minimize the Euclidean residual in L⁻¹ coordinates.
    lower = [[0.0] * n for _ in rows]
    for i in range(n):
        for j in range(i + 1):
            value = covariance[i][j] - fsum(lower[i][k] * lower[j][k] for k in range(j))
            lower[i][j] = sqrt(value) if i == j else value / lower[j][j]

    def whiten(vector):
        result = []
        for i, value in enumerate(vector):
            correction = fsum(lower[i][j] * result[j] for j in range(i))
            result.append((value - correction) / lower[i][i])
        return result

    residual = []
    for axis, row in zip(axes, rows, strict=True):
        z = float(axis["coordinate"].removeprefix("z="))
        residual.append(float(row["values"]["value"]) - 25 - 5 * log10(distance(z)))
    intercept = whiten([1] * n)
    return fsum(x*y for x, y in zip(intercept, whiten(residual), strict=True)) / fsum(
        x*x for x in intercept)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--std-data", type=Path, help="also replay the Pantheon+ normalization fit")
    args = parser.parse_args()
    witness = json.loads(Path(__file__).with_name("witness.json").read_text())
    source = {"little_h": "0.7103", "b": "0.02270", "cdm": "0.1216", "clumping": "0.61"}
    assert all(witness[key] == value for key, value in source.items())
    h, b, cdm, clumping = map(Q, source.values())
    for value in (Q(0), clumping, Q(6)):
        fractions, densities = m1_zones(value)
        assert min(fractions) >= 0
        assert sum(fractions) == 1
        assert sum(f*d for f, d in zip(fractions, densities, strict=True)) == 1
        assert sum(f*(d - 1)**2 for f, d in zip(fractions, densities, strict=True)) == value
        assert fractions[0] == Q(2, 3) * value / (Q("0.54") + value)
        assert densities[2] == 1 + value / Q("0.6")
        # Uniform per-baryon ionization must survive baryon-weighted averaging.
        assert sum(f*d*Q(1, 4) for f, d in zip(fractions, densities, strict=True)) == Q(1, 4)
    matter = float((b + cdm + Q("0.000644")) / h**2)
    assert abs(matter - 0.2873) < 0.0002  # separately summarized Table I marginal
    assert isclose(100 * float(h), 71.03)
    hubble = 100 * float(h)
    steps = 4096

    def distance(z):
        radial = z / steps * fsum(1 / sqrt(1 - matter + matter*(1 + z*(i + 0.5)/steps)**3)
                                 for i in range(steps))
        return (1 + z) * 299792.458 / hubble * radial

    dl = distance(0.5)
    mb = float(witness["M_B"].split()[0])
    magnitude = mb + 25 + 5 * log10(dl)
    if args.std_data:
        profile = profile_magnitude(args.std_data, distance)
        assert isclose(mb, profile, rel_tol=0, abs_tol=0.000005)
        print(f"Pantheon+ retained-shape GLS normalization = {profile:.8f} mag")
    age = (3.085677581491367e19 / 31557600e9 / hubble) * (
        2 / (3 * sqrt(1 - matter)) * asinh(sqrt((1 - matter) / matter)))
    assert 22 < magnitude < 24
    assert 13 < age < 15
    # Sound-speed integral at Table I's supplied epochs. This checks the effect
    # of moving the endpoint; it does not recompute that endpoint from ionization.
    photons = 2.47298e-5  # blackbody omega_gamma at 2.7255 K
    radiation = photons * (1 + 7 / 8 * (4 / 11)**(4 / 3) * 3.046)

    def sound_horizon(drag_z, omega_b, omega_c):
        da = 1 / ((1 + drag_z) * steps)
        points = ((i + 0.5) * da for i in range(steps))
        integrand = (1 / sqrt(3 * (1 + 3 * omega_b * a / (4 * photons))
                             * (radiation + (omega_b + omega_c) * a)) for a in points)
        return (299792.458 / 100) * da * fsum(integrand)

    m1_drag = sound_horizon(1076.9, float(b), float(cdm))
    lcdm_drag = sound_horizon(1059.94, 0.02237, 0.1200)
    assert abs(m1_drag - 144.89) < 0.2 and abs(lcdm_drag - 147.10) < 0.2
    print(f"M1 Table I H0={hubble:.2f}, b={float(clumping):.2f}; D_L(0.5)={dl:.6f} Mpc")


if __name__ == "__main__":
    main()
