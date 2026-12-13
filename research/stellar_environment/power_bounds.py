"""Rational bounds on the benchmark minimax power, conditional on the native fits."""

from fractions import Fraction as F

from projection import minimal_controls

# Conservative separations. Each is verified below against the actual enclosures.
SEP = {
    "potential_0_4": "2.60289",
    "potential_18_1": "4.90056",
    "potential_50_0": "6.68410",
    "acceleration_1_4": "3.42380",
    "acceleration_50_0": "4.01955",
}


def normalization():
    def atan(x):
        partial = sum((-1) ** i * x ** (2 * i + 1) / (2 * i + 1) for i in range(24))
        return partial, partial + x**49 / 49

    # Machin's identity with consecutive alternating-series bounds.
    a, b = atan(F(1, 5))
    c, d = atan(F(1, 239))
    pi_lo, pi_hi = 16 * a - 4 * d, 16 * b - 4 * c
    small, large = F("0.39894228040143267"), F("0.39894228040143269")
    if not 2 * pi_hi * small**2 < 1 < 2 * pi_lo * large**2:
        raise ValueError("unverified Gaussian normalization")
    return small, large


def normal(z):
    """Integrate the odd and even Taylor polynomials of exp(-t^2/2)."""
    if not isinstance(z, F) or not 0 <= z < 7:
        raise ValueError("require a rational argument in [0,7)")
    lo, hi = normalization()
    partial, term = F(0), z
    for i in range(150):
        partial += term / (2 * i + 1)
        term *= -z * z / (2 * (i + 1))
    if partial < 0 or term < 0:
        raise ValueError("invalid series")
    return F(1, 2) + lo * partial, F(1, 2) + hi * (partial + term / 301)


def verify_power(bounds, controls):
    if set(minimal_controls(controls)) != set(SEP):
        raise ValueError("control covering changed")
    _, full = bounds["calibrator"]
    g = F("0.00267")
    size = F(0)
    # The field module proves the two bounds on 11.25 log10(1.032).
    for key, bound in SEP.items():
        sep = F(bound)
        _, var = bounds[key]
        lower, upper = var[0] - full[1], var[1] - full[0]
        if lower <= 0 or upper * sep**2 >= F("0.1538965945") ** 2:
            raise ValueError(f"{key} lacks the promised separation")
        size += 1 - normal(sep - g)[0]
    floor = bounds["potential_0_4"][1][0] - full[1]
    ceiling = F("2.60290")
    if floor * ceiling**2 <= F("0.1538965946") ** 2:
        raise ValueError("upper separation not verified")
    z = F("2.575829")
    lo, hi = normal(g)[0], normal(ceiling - z)[1]
    if not (
        size < F("0.005")
        and normal(z)[1] < F("0.995")
        and F("0.501065") < lo <= hi < F("0.510800")
    ):
        raise ValueError("size or minimax guarantee failed")
    return size, lo, hi
