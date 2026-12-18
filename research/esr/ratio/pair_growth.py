"""Test two distinct late GR completions with the same matter prior and growth rules."""

from types import SimpleNamespace

import numpy as np

from control_growth import Field
from control_growth import run as growth
from growth_intersection import run as intersection
from pair_verify import points
from releases import options
from shear_degeneracy import Orbit

# isort: split
from histories import T, W


class Mapped(Field):
    def derivatives(self, N, mass):
        _, w, b = self.r.theta
        x = np.exp(-N)
        # Analytic derivatives in N=ln(a). Matter is subtracted by Field.
        z = x - 1
        L = 1 + b * z * ((1 + w * ((1 + z[..., None] * T) ** 3 - 1)) ** (-0.5) @ W)
        S = 1 + w * (x**3 - 1)
        S1 = -3 * w * x**3
        S2 = -3 * S1
        S3 = -3 * S2
        L1 = -b * x / np.sqrt(S)
        g = -1 - 0.5 * S1 / S
        L2 = L1 * g
        L3 = L1 * (g * g - 0.5 * (S2 / S - (S1 / S) ** 2))
        f = L**4
        f1 = 4 * L**3 * L1
        f2 = 12 * L**2 * L1**2 + 4 * L**3 * L2
        f3 = 24 * L * L1**3 + 36 * L**2 * L1 * L2 + 4 * L**3 * L3
        return (
            S * f,
            S1 * f + S * f1,
            S2 * f + 2 * S1 * f1 + S * f2,
            S3 * f + 3 * S2 * f1 + 3 * S1 * f2 + S * f3,
        )


def check_rates(model, t, z):
    # Compute J/dust scaling without differentiating the Friedmann solution.
    x = 1 + z
    r, I = model.evaluate(np.clip(z, 0, 2.81), t)
    w, b = t[1:]
    u = 1 / (1 - b * I)
    return np.column_stack((1 / (x**3 * r**2), w * u**4 + 4 * b * u / (3 * r * x**2)))


def histories(a):
    for _, key, _, t, A in points(a.out):
        if not key.startswith("both_"):
            continue
        side = key.removeprefix("both_")
        r = SimpleNamespace(model=Orbit(), theta=t, amp=[A])
        # The high endpoint conflicts with the 30% premise before growth.
        for d in [0.25, 0.30] if side == "low" else [0.25]:
            tag = f"dust{round(d * 100):03d}"
            yield side, "mapped", tag, Mapped(tag, r, d)


def groups(a):
    for row in histories(a):
        yield "pair", *row


if __name__ == "__main__":
    a = options()
    growth(a, histories, "pair", check_rates)
    intersection(a, groups, ("pair",), "pair_growth")
