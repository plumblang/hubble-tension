"""Conditional upper bound on the flat dust+vacuum duration with one SN intercept."""

import csv
from fractions import Fraction as F

import numpy as np
from age_shape import area
from observations import Library, pinned, options
from render import literal
from resolution import extra, proof


# Round the nonnegative projection of the upper sums of C^-1 residuals.
# Only the signs, zero total weight and final contrast matter for the bound.
def weights(sn):
    z = sn.z
    y = 5 * np.log10((1 + z) * area(z, 0.29, clock=False)) - sn.y
    W = sn.W.T @ sn.W
    d = y - (W @ y).sum() / W.sum()
    raw = W @ d
    cumulative = np.rint(np.maximum(0, np.cumsum(raw[::-1]))).astype(int)
    return [int(v) for v in np.diff(np.r_[0, cumulative])[::-1]]


def content(lib):
    sn = lib.block("dovekie_split")
    w = weights(sn)
    name = "data/dovekie_split_cov.csv"
    raw = pinned(lib.root / name, lib.lock["artifacts"][name]["sha256"])
    matrix = [[F(v) for v in row] for row in csv.reader(raw.decode().splitlines())]
    projected = [sum(i * j for i, j in zip(row, w, strict=True)) for row in matrix]
    sources = lib.data("dovekie_split_means.json")["rows"]
    axes = lib.data("dovekie_split_axes.json")["items"]
    lines = [
        """import std.math.quadrature (gauss_legendre_8)
import std.astronomy.ladder.megamaser_2020
import std.astronomy.supernovae.des_dovekie

-- Dust and vacuum, no radiation, common SN intercept, flat FLRW.
-- This is a conditional bound, with NO measurement of the target duration.
-- The last column is the exact product of the pinned 22x22 covariance
-- and the integer weight vector, computed externally in disk_bound.py.
table contrasts(z,y,w,tail,projected)"""
    ]
    for i, (a, r, weight, q) in enumerate(
        zip(axes, sources, w, projected, strict=True)
    ):
        z = a["coordinate"].split("=")[1]
        y = r["values"]["value"]
        lines.append(f"  | b{i} => {z}, {y}, {weight}, {sum(w[i:])}, {literal(q)}")
    disks = {
        r["label"]: r["values"]
        for r in lib.data("megamaser_2020_disks.table.json")["rows"]
    }
    lines.append("""
-- For F=1+m*S the derivative of ln(1/sqrt(F)) in m is -S/(2F).
-- Its magnitude increases with redshift, so the cumulative distance
-- log derivative also decreases. The same order applies to separated windows.
claim ordered_derivatives: forall a in [0,42], forall b in [0,42], forall m in [0,50],
    b*(1+m*a) - a*(1+m*b) == b-a
  expect conditional_result
  by exact_symbolic
claim upper_sums:
    sum(r in contrasts,r["w"]) == 0
    and sum(r in contrasts,min(r["tail"],0)) == 0
    and sum(i in range(0,21),
       abs(contrasts[i]["tail"]-contrasts[i+1]["tail"]-contrasts[i]["w"])) == 0
    and contrasts[21]["tail"] == contrasts[21]["w"]
    and sum(i in range(0,21), min(0,contrasts[i+1]["z"]-contrasts[i]["z"])) == 0
    and sum(r in contrasts,abs(r["w"])) < 1100
    and sum(i in range(0,6),contrasts[i]["w"]) == -288
  expect conditional_result
  by exact_rational
def pivot = 0.29
def inverse(z) = 1/sqrt(1+pivot*((1+z)^3-1))
def integral(z) = z / 20 * sum(i in range(0,10),sum(w in gauss_legendre_8,
    w["weight"] * inverse(z*(2*i+1+w["node"])/20)))
-- The maximal GL8 half-panel is 1.02/20. The disk of analyticity has
-- radius 0.18*x, giving a ratio at most 0.284. See README for transport.
claim integration_margins:
    sum(r in contrasts, max(0,r["z"]-1.02)) == 0
    and 1.02 / 20 < 0.18*0.284
    and 6*0.284^16/(1-0.284)+3e-28 < 2e-8
    and 3 * 1100 * 2e-8 / 0.5 < 0.001
  expect conditional_result
  by interval_enclosure
def contrast = sum(r in contrasts,
    r["w"] * (5*log10((1+r["z"])*integral(r["z"])) - r["y"]))
def variance = sum(r in contrasts,r["w"] * r["projected"])
-- A 0.005 mag allowance reduces the positive contrast by at most 1.44.
-- The margins include slack for numerical integration. See README.
claim shape_floor:
    contrast > 29.75 and variance > 29.1 and variance < 29.12
    and (29.74 - 288*0.005)^2 > 27*29.12
  expect conditional_result
  by interval_enclosure

-- At larger m, fixing this duration increases all the low-redshift
-- angular distances. A longer duration increases them further.
def high_time = 0.05 * sum(i in range(0,4),sum(w in gauss_legendre_8,
    w["weight"] * inverse(1.8+0.05*(2*i+1+w["node"])) / (2.8+0.05*(2*i+1+w["node"]))))
def h680 = high_time / (0.68 Gyr)
def at_flow(v,s,n) = (v - n * sqrt(s^2+250^2)) / 299792.458
def disk(z) = (299792.458 km/s) / h680 * integral(z) / (1+z)
claim increasing_branch: forall z in [0,0.1], forall m in [0,50],
    (1+z)/sqrt(1+m*((1+z)^3-1)) - z > 0
  expect conditional_result
  by interval_enclosure
claim time_normalization:
    h680 / (1 km/s/Mpc) > 65.98 and h680 / (1 km/s/Mpc) < 65.99
    and 2^2+2.75^2 > 11.0705
  expect conditional_result
  by interval_enclosure""")
    for name, width in (("ngc5765b", 2), ("cgcg074064", 2.75)):
        d = disks[name]
        lines.append(f"""
def limit_{name} = at_flow({d["velocity"]},{d["velocity_sigma"]},{width})
claim flow_{name}:
    at_flow({d["velocity"]},{d["velocity_sigma"]},4) > 0
    and at_flow({d["velocity"]},{d["velocity_sigma"]},-4) < 0.1
    and disk(limit_{name}) > ({d["distance_hi"]} + 0.1) * (1 Mpc)
  expect conditional_result
  by interval_enclosure""")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    a = options(extra)
    proof(a, "bound.plumb", content(Library(a.std)), "age_disk_limit.csv")
