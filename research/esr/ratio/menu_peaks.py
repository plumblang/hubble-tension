"""Replay the DR1 peak checks and compressed DES contrasts for every fitted witness."""

import csv

import numpy as np

from checks import project
from cluster_fit import baseline, bilinear, table
from cluster_proof import cell, functions, literal, reference
from cluster_strict import COUNT, NAMES, profiles
from joint_audit import Contrast
from menu_verify import PANEL, parse, prefix, render, verify
from ratio_proof import claim
from releases import EXP, MODELS, options, write
from sn_calibration import MAG, catalogs
from transition_proof import tree


def compress(d, n=18):
    # Barycentric interpolation of the distance relative to coasting,
    # in log(1+z) over this contrast only. Check against the unbinned sum.
    a, b = np.log([1.1, 1.706])
    angle = (np.arange(n) + 0.5) * np.pi / n
    x = np.cos(angle)
    z = np.expm1(a + (b - a) * (1 + x) / 2)
    t = 2 * (d.coast - a) / (b - a) - 1
    den = t[:, None] - x
    if np.min(abs(den)) < 1e-10:
        raise ValueError("interpolation pole")
    w = (-1.0) ** np.arange(n) * np.sin(angle) / den
    proj = d.w @ (w / w.sum(axis=1, keepdims=True))
    return z, proj


def candle(tag, k, d, m, t, *, bind=False):
    value, residual = d.check(m, t)
    z, w = compress(d)
    ref = (MAG * w) @ np.log(m.evaluate(z, t)[1] / np.log1p(z))
    if abs(value - ref) > 1e-8 or abs(residual) >= 4.2:
        raise ValueError((tag, k, value, ref, residual))
    pred = tree(
        f"({literal(v)})*ln({tag}_radial({literal(y)}) / ln(1+{literal(y)}))"
        for v, y in zip(w, z, strict=True)
    )
    name = tag + "_" + k
    text = f"def {name}_mag = (5/ln(10))*{pred}\n"
    # Expanding the transformed lens distance twice reaches the call limit.
    mag = "v" if bind else name + "_mag"
    prefix = f"let v = {name}_mag in " if bind else ""
    text += claim(
        name + "_limits",
        f"""{prefix}({mag} - ({literal(value)}))^2 < 1/10000000000000000
    and ({mag} - {literal(d.mean)})^2 < (4.2 * {literal(d.sigma)})^2""",
    )
    return text


def verifier(args, separate=False, models=MODELS, *, bind=False):
    data = list(profiles(args.out))
    z = np.array([p.z for p in data])
    pivot = float(table(args.out / "cluster_convention.csv")[2]["amplitude"])
    fid = np.array(baseline(z)) * pivot
    header = reference(args.out, data)
    header += """-- Each point has the same history and amplitude as its Gaussian tests.
-- Condition on the two measured within-DES contrasts, their projected
-- covariance and a numerical interpolation of each log distance on 18
-- nodes. Also require agreement with the direct contrast within 1e-8 mag.
"""
    for line in (EXP / "native/models.plumb").read_text().splitlines():
        if line.startswith(("def exponential(", "def indexpower(")):
            header += line + "\n"
    phot = dict(zip(("yfive", "dovekie"), map(Contrast, catalogs(args)), strict=True))

    def job(group, name):
        text = header
        expected = {}
        for law, s, k, t, a in group:
            tag = f"{law if separate else prefix(args)}_{s}_{k}"
            m = models[k]
            text += functions(tag, m, t, render)
            text += f"def {tag}_amplitude = {literal(a)}\n"
            expected[tag] = [s, k]
            coords = a * np.array(m.evaluate(z, t)) / fid
            for g, u, v in zip(data, *coords, strict=True):
                loss = bilinear(g.grid, u, v)
                if not 0 <= loss < g.cuts[COUNT]:
                    raise ValueError("peak cost")
                row = {
                    "panel": "strict",
                    "parallel": u,
                    "transverse": v,
                    "loss": loss,
                    "cut": g.cuts[COUNT],
                    "outcome": "within",
                }
                text += cell(tag, g, [row], sets=NAMES)
            for key, d in phot.items():
                text += candle(tag, key, d, m, t, bind=bind)
        found, digest = project(args, name, {"suite.plumb": text}, "suite.plumb")
        checks = {
            tag + "_" + k + "_limits"
            for tag in expected
            for k in [*phot, *(g.tag for g in data)]
        }
        refs = {"reference_" + g.tag for g in data} | {"reference_scale"}
        if set(found) != checks | refs:
            raise ValueError("claim mismatch")
        for key, row in found.items():
            if (
                row["disposition"].get("outcome", {}).get("outcome")
                != "conditional_result"
            ):
                raise ValueError((key, row["disposition"]))
        return [[s, k, name, digest] for s, k in expected.values()]

    return job


def run(args):
    data = verify(args, "peaks", verifier(args))
    path = args.out / (prefix(args) + "_peaks.csv")
    if args.replay:
        with path.open() as f:
            old = list(csv.reader(f))[1:]
        if data != [r for r in old if not args.selected or r[1] in PANEL]:
            raise ValueError("peak receipts changed")
    elif args.selected:
        raise ValueError("selected only during replay")
    else:
        write(path, "sample model project body_sha256", data)


if __name__ == "__main__":
    run(options(parse))
