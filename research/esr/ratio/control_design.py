"""Retrospective design for rates averaged across non-overlapping redshift windows."""

from itertools import chain, combinations

import numpy as np

from continuation import radial
from control_growth import controls
from joint import MAIN
from local_light import restricted
from local_refit import BENT
from menu_summary import snapshot
from releases import MODELS, options, write

Z = np.arange(2, 28) / 10
HALF = 0.10
PAIRS = np.array([(i, j) for i, j in combinations(range(len(Z)), 2) if j - i >= 2])
TRIPLES = np.array(
    [(i, j, k) for i, j, k in combinations(range(len(Z)), 3) if min(j - i, k - j) >= 2]
)
LOOKUP = {tuple(v): j for j, v in enumerate(PAIRS)}
OUTER = [LOOKUP[i, k] for i, j, k in TRIPLES]
FOCUS = (
    ("fluid", "continued"),
    ("cpl", "continued"),
    ("b4_05_12345", "continued"),
    (BENT, "continued"),
    ("fluid", "dust025"),
    ("cpl", "canonical"),
    ("b4_05_12345", "dust025"),
    (BENT, "dust025"),
)


def windows(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return Z[:, None] + HALF * x, w / 2


def logs(m, t, nodes):
    z, w = nodes
    y = radial(m, t, z.ravel()).reshape(z.shape)
    if not np.all(y > 0):
        raise ValueError("non-positive window")
    return np.log(y @ w)


def predictions(a):
    raw = (r for r in snapshot(a) if r[0] == "continued")
    out = {}
    fine, check = windows(64), windows(32)
    for law, s, k, t, _ in chain(raw, restricted(a.out), controls(a.out)):
        m = MODELS[k]
        y = logs(m, t, fine)
        if np.max(abs(y - logs(m, t, check))) > 2.0e-11:
            raise ValueError((k, "quadrature"))
        out.setdefault((k, law), {})[s] = y
    if any(set(d) != set(MAIN) for d in out.values()):
        raise ValueError("calibration coverage")
    return {key: np.stack([d[s] for s in MAIN]) for key, d in out.items()}


def reference(order):
    z, w = windows(order)
    h = (1 + z) ** 3 - 1

    def evaluate(index, om):
        return np.log((1 / np.sqrt(1 + h[index] * om[..., None])) @ w)

    return evaluate


def profile(values, order=16):
    """Minimize log residual range over Omega_m in [0,1] for each triplet."""
    evaluate = reference(order)
    a, b = PAIRS.T
    q = values[..., b] - values[..., a]
    low, high = np.zeros_like(q), np.ones_like(q)
    # All high-minus-low log residuals increase with Omega_m. Equalizing
    # the outer residuals is minimax for three bins, with endpoint clipping.
    for _ in range(47):
        mid = (low + high) / 2
        rise = evaluate(b, mid) - evaluate(a, mid) > q
        low, high = np.where(rise, mid, low), np.where(rise, high, mid)
    i, j, k = TRIPLES.T
    om = ((low + high) / 2)[..., OUTER]
    res = np.stack([values[..., n] - evaluate(n, om) for n in [i, j, k]], axis=-1)
    width = np.ptp(res, axis=-1)
    return om, res, width


def experiments(a):
    grid = predictions(a)
    low, high = PAIRS.T
    l0 = grid["lcdm", "continued"]
    base = l0[:, high] - l0[:, low]
    rows, best, points = [], [], []
    focused = {}
    for key, vals in grid.items():
        if key == ("lcdm", "continued"):
            continue
        q = vals[:, high] - vals[:, low]
        gap = abs(base[:, None, :] - q[None, :, :])
        shared = np.minimum(gap[0, 0], gap[1, 1])
        wide = np.min(gap, axis=(0, 1))
        for tag, ix in (
            ("same", np.argmax(shared)),
            ("either", np.argmax(wide)),
            ("target", LOOKUP[5, 13]),
        ):
            rows.append(
                [
                    *key,
                    tag,
                    Z[low[ix]],
                    Z[high[ix]],
                    *np.exp(base[:, ix]),
                    *np.exp(q[:, ix]),
                    shared[ix],
                    wide[ix],
                    shared[ix] / 6,
                    wide[ix] / 6,
                ]
            )

        om, res, width = profile(vals)
        gaps = np.min(width, axis=0)
        if key in FOCUS:
            fine = profile(vals, 32)
            if np.max(abs(width - fine[-1])) > 1.0e-10:
                raise ValueError("triplet convergence")
            focused[key] = (om, res, width)
        n = np.argmax(gaps)
        best.append([*key, *Z[TRIPLES[n]], *om[:, n], *width[:, n], gaps[n] / 4])
    for label, keys in [
        ("power_and_cpl", FOCUS[:2]),
        ("with_polynomials", FOCUS[:4]),
        ("reconstructed", FOCUS[4:6]),
        ("reconstructed_all", FOCUS[4:]),
        ("all_eight", FOCUS),
    ]:
        floor = np.min([focused[k][2] for k in keys], axis=(0, 1))
        j = np.argmax(floor)
        for k in keys:
            om, res, width = focused[k]
            for u, s in enumerate(MAIN):
                y = grid[k][u, TRIPLES[j]]
                l = res[u, j]
                offset = (l.max() + l.min()) / 2
                points.append(
                    [
                        label,
                        *k,
                        s,
                        *Z[TRIPLES[j]],
                        om[u, j],
                        *np.exp(y),
                        *np.exp(y - l + offset),
                        *(l - offset),
                        width[u, j] / 4,
                        floor[j] / 4,
                    ]
                )
    write(
        a.out / "control_pairs.csv",
        "model law design lo hi lcdm lcdm_step model_common model_step same_gap any_gap same_sd any_sd",
        rows,
    )
    write(
        a.out / "control_triples.csv",
        "model law lo mid hi omega omega_step width width_step radius",
        best,
    )
    write(
        a.out / "control_joint.csv",
        "group model law sample lo mid hi omega y1 y2 y3 ref1 ref2 ref3 e1 e2 e3 radius minimum",
        points,
    )


if __name__ == "__main__":
    experiments(options())
