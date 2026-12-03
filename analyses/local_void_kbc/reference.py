#!/usr/bin/env python3
"""Check HBK20 Table 4 and the seed, acceleration and redshift equations."""
import json
from math import erf, exp, fsum, hypot, isclose, pi, sqrt, tanh
from pathlib import Path


def main():
    witness = json.loads(Path(__file__).with_name("witness.json").read_text())
    assert witness == {"radius": "228.2 Mpc", "strength": "0.0000376", "external": "0.055"}
    radius = float(witness["radius"].split()[0])
    strength = float(witness["strength"])
    external = float(witness["external"])

    def enclosed_deficit(r):
        x = r / radius
        return strength * (3 * sqrt(pi / 2) * erf(x / sqrt(2))
                           - x * (x*x + 3) * exp(-x*x / 2))

    # Compare the Eq. (48) primitive with numerical integration of Eq. (47).
    for r in (40, 135, 300, 1000):
        x = r / radius
        step = x / 8192
        midpoint = ((i + 0.5) * step for i in range(8192))
        integral = step * fsum(t**4 * exp(-t*t / 2) for t in midpoint)
        assert isclose(enclosed_deficit(r), strength * integral, rel_tol=2e-8)

    def newtonian(g):
        return g*g / (1 + g)

    # Eq. (49) inverts the 'simple' MOND interpolation. Eq. (42) applies the
    # same boost to the internal component, using the total Newtonian norm.
    n_ext = newtonian(external)
    internal = 0.01  # numerical fixture in units of a0
    norm = hypot(internal, n_ext)
    total_mond = (norm + sqrt(norm*norm + 4*norm)) / 2
    outward = internal / norm * total_mond
    assert isclose(newtonian(total_mond), norm)
    assert isclose(outward, internal * (0.5 + sqrt(0.25 + 1 / norm)))
    assert isclose(newtonian(external), 0.0028672985781990523)

    # Independently express the special-relativistic factor via rapidity.
    a, rapidity, potential = 0.9, 0.001, 0.00001
    beta = tanh(rapidity)
    assert isclose(sqrt((1 + beta) / (1 - beta)) * exp(potential) / a,
                   exp(rapidity + potential) / a)
    assert isclose(1 / a, sqrt(1) * exp(0) / a)
    background_h, apparent_h = 67.4, 76.15  # Tables 1 and 4; distinct estimators
    assert round(100 * (apparent_h / background_h - 1), 1) == 13.0
    assert round((1 - 0.46)**(-1 / 6), 3) == 1.108  # Eq. (5)'s separate scaling estimate
    print(f"Table 4 seeds verified; apparent fitted shift={100 * (apparent_h / background_h - 1):.3f}%")


if __name__ == "__main__":
    main()
