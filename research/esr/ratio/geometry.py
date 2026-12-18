"""Construct mutually exclusive geometry reductions. D_M, D_H and D_V in ruler units."""

import numpy as np

from releases import AP, DH, DM, DV, HDM, Block, angular, forest, join, unified

# isort: split
from fitting import Rulers


def replacements(args, d):
    if np.any(d.cov[np.not_equal.outer(d.z, d.z)] != 0):
        raise ValueError("cross-bin covariance needs preserving on replacement")
    foreground = d.subset(d.z < 0.8)
    galaxies = d.subset(d.z < 2)
    f = forest(args)
    s = angular(args)
    u = unified(args)
    trees = {
        "official": galaxies,
        **{name: join(foreground, b) for name, b in u.items()},
    }
    forest_parts = {"bao": d.subset(d.z > 2), **f}
    return trees, forest_parts, s


def panels(args, d):
    g, f, s = replacements(args, d)
    return {
        "official": d,
        "unified": join(g["unified"], f["bao"]),
        "narrow": join(g["narrow"], f["bao"]),
        "narrow_mask": join(g["narrow"], f["bao"], s["des_mask"]),
        "narrow_full": join(g["narrow"], f["full"]),
        "narrow_split": join(g["narrow"], f["split"]),
        "narrow_smooth": join(g["narrow"], f["smooth"]),
        "official_full": join(g["official"], f["full"]),
        "official_smooth": join(g["official"], f["smooth"]),
        "expanded": join(g["narrow"], f["full"], s["des_mask"]),
    }


def eboss(e):
    return Block(np.repeat([0.698, 1.48], 2), e.y, e.cov, np.tile([DM, DH], 2))


def calc(b, r, I):
    values = np.select(
        [b.role == DH, b.role == DM, b.role == DV, b.role == AP, b.role == HDM],
        [r, I, np.cbrt(b.z * I**2 * r), I / r, r / I],
        default=np.nan,
    )
    if not (np.all(np.isfinite(values)) and np.all(values > 0)):
        raise ValueError("unrecognized geometry or nonpositive data")
    return values


def scaled(b):
    return np.isin(b.role, [DH, DM, DV])


def score(b, r, I, amp=None):
    raw = calc(b, r, I)
    a = scaled(b)
    v = b.W @ (a * raw)
    y = b.W @ (b.y - (~a) * raw)
    if amp is None:
        amp = v @ y / (v @ v) if a.any() else 1.0
    if amp <= 0 or not np.isfinite(amp):
        raise ValueError("nonpositive scale")
    d = amp * v - y
    return amp, d @ d


class Geometry(Rulers):
    """Variable projection of a shared positive scale, with optional AP-only coordinates."""

    def __init__(self, b):
        self.mode = "common"
        self.block = b
        self.z = b.z
        self.yw = b.W @ b.y
        self.scale = scaled(b)
        if not np.any(self.scale):
            raise ValueError("no scale in geometry")

    def prediction(self, r, distance, dr, dI):
        value = calc(self.block, r, distance)
        role = self.block.role
        j = np.where((role == DH)[:, None], dr, dI)
        for item in [DV, AP, HDM]:
            mask = role == item
            if not np.any(mask):
                continue
            dh = dr[mask] / r[mask, None]
            dm = dI[mask] / distance[mask, None]
            change = {DV: (dh + 2 * dm) / 3, AP: dm - dh, HDM: dh - dm}[item]
            j[mask] = value[mask, None] * change
        return value, j

    def profile(self, g, jac, y):
        W = self.block.W
        v = W @ (self.scale * g)
        f = W @ ((~self.scale) * g)
        dv = W @ (self.scale[:, None] * jac)
        df = W @ ((~self.scale)[:, None] * jac)
        a = (y - f) @ v / (v @ v)
        da = ((y - f - 2 * a * v) @ dv - v @ df) / (v @ v)
        return a * v + f, a * dv + df + np.outer(v, da), np.array([a])
