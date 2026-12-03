#!/usr/bin/env python3
"""Check the fixed Fig. 2 benchmark and luminosity scaling in Eqs. (8), (12)–(14)."""
import json
from math import fsum, isclose, log10, sqrt
from pathlib import Path


def main():
    point = json.loads(Path(__file__).with_name("witness.json").read_text())
    assert point == {"little_h": "0.6736", "om": "0.3153", "prior_g": "0.88",
                     "M_B": "-19.244 mag"}
    h = 100 * float(point["little_h"])
    matter = float(point["om"])
    earlier_g = float(point["prior_g"])
    local_mb = float(point["M_B"].split()[0])

    def rate(z):
        return h * sqrt(matter * (1 + z)**3 + 1 - matter)

    def magnitude_shift(z):
        g = 1 if z <= 0.01 else earlier_g
        return -2.5 * log10(g**(-1.5))

    assert isclose(rate(0), 67.36)
    assert magnitude_shift(0.01) == 0
    shift = magnitude_shift(0.010001)
    assert isclose(shift, 15 / 4 * log10(earlier_g), rel_tol=1e-14)
    assert abs(shift - 5 * log10(67.36 / 73.2)) < 0.04  # rounded Eq. (7) target
    assert round(10**(4 * (-0.2) / 15), 2) == earlier_g
    assert isclose(-19.401 - local_mb, -0.157)  # two published marginals, before approximation
    z = 0.5
    steps = 4096
    dl = (1 + z) * 299792.458 * z / steps * fsum(1 / rate(z * (i + 0.5) / steps)
                                                  for i in range(steps))
    assert 2800 < dl < 3100
    print(f"Fig. 2 H0={h:.2f}; Delta M_B={shift:.6f} mag; D_L(0.5)={dl:.6f} Mpc")


if __name__ == "__main__":
    main()
