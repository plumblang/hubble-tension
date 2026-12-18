"""Verify unchanged histories at 2.81, including failed predictions."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import batched, chain
from math import comb

from checks import project
from cluster_fit import table
from cluster_proof import functions, literal
from high_forest import variants
from menu_verify import PANEL, parse, points, refitted, render
from predictions import FOREST_CUT
from ratio_proof import claim
from releases import EXP, MODELS, options, write
from transition_proof import tree

HEADER = """-- Conditional high-redshift challenge. Same polynomial coordinate
-- and coefficients through z=2.81. Keep the original scale for frozen
-- predictions. A refit has its own common scale and a new receipt.
-- Compare to the weighted moments of the combined split forest chain.
-- Template transfer, effective redshift, Gaussian approximation, distance
-- laws and quadrature are external conditions. Each claim checks the
-- recorded pattern of outcomes. It can affirm the indicated failure.
import std.cosmology.flrw (E_flat)
import std.math.quadrature (gauss_legendre_8)
"""
FOCUS = (*PANEL, "b1_10_123456789a", "b2_05_13", "b0_05_12345")


def header(args):
    text = HEADER
    for line in (EXP / "native/models.plumb").read_text().splitlines():
        if line.startswith(("def exponential(", "def indexpower(", "def fluid(")):
            text += line + "\n"
    g = next(variants(args))
    for k, v in zip(
        ("uobs", "vobs", "uu", "uv", "vv", "budget"),
        [*g.y, g.c[0, 0], g.c[0, 1], g.c[1, 1], FOREST_CUT],
        strict=True,
    ):
        text += f"def {k} = {literal(v)}\n"
    text += """
def qjoint(x,y) = vv*x^2 - 2*uv*x*y + uu*y^2
def qangular(h,d) = (h*vobs-d*uobs)^2
def vangular(h,d) = h^2*vv + d^2*uu - 2*h*d*uv
"""
    return text


def positive(key, m, t):
    if not getattr(m, "n", 0):
        return ""
    u = key + "_umax"
    text = f"def {u} = {key}_axis(2.81)\n"
    q = m.coefficients(t)
    # At v in [0,1], the polynomial on 1+(u_max-1)v has controls
    # blossom(1,...,1,u_max,...,u_max). Check all of them.
    widths = []
    for j in range(m.n + 1):
        c = tree(
            f"{literal(x)} * {comb(j, k)} * {u}^{k} * (1-{u})^{j - k}"
            for k, x in enumerate(q[m.n - j :])
        )
        widths.append(c + ">0")
    return text + claim(key + "_domain", f"{u} > 1 and " + " and ".join(widths))


def source(group, data, models=MODELS):
    text = ""
    expected = set()
    for kind, s, k, t, a in group:
        m = models[k]
        key = f"{kind}_{s}_{k}"
        text += functions(key, m, t, render)
        r = data[s, k]
        flag = "fixed_" if kind == "menu" else ""
        verdict = r[flag + "result"]
        y, z = key + "_u", key + "_v"
        text += f"def {y} = {literal(a)}*{key}_r(2.81)\ndef {z} = {literal(a)}*{key}_radial(2.81)\n"
        name = key + "_coordinates"
        expected.add(name)
        if verdict == "nonpositive":
            text += claim(name, f"{y}<0")
            continue
        if getattr(m, "n", 0):
            text += positive(key, m, t)
            expected.add(key + "_domain")
        u, v = literal(float(r[flag + "U"])), literal(float(r[flag + "V"]))
        text += claim(
            name,
            f"{y}>0 and {z}>0 and ({y}-{u})^2 < 1/100000000000000 and ({z}-{v})^2 < 1/100000000000000",
        )
        conditions = {
            "U": (f"({y}-uobs)^2", "9*uu"),
            "V": (f"({z}-vobs)^2", "9*vv"),
            "joint": (f"qjoint({y}-uobs,{z}-vobs)", "budget*(uu*vv-uv^2)"),
            "AP": (f"qangular({y},{z})", f"9*vangular({y},{z})"),
        }
        failed = set() if verdict == "within" else set(verdict.split("|"))
        if not failed <= conditions.keys():
            raise ValueError(verdict)
        test = " and ".join(
            l + (" > " if gate in failed else " < ") + h
            for gate, (l, h) in conditions.items()
        )
        name = key + ("_miss" if failed else "_within")
        expected.add(name)
        text += claim(name, test)
    return text, expected


def run(args):
    text = header(args)
    data = {(r["sample"], r["model"]): r for r in table(args.out / "high_fit.csv")}
    panel, other = [], []
    for row in chain(points(args.out), refitted(args.out)):
        (panel if row[2] in FOCUS else other).append(row)
    groups = [tuple(panel)]
    if not args.selected:
        groups.extend(batched(other, 28))

    def check(it):
        j, group = it
        name = f"high_points_{j:02d}"
        src, expected = source(group, data)
        claims, digest = project(
            args, name, {"continuation.plumb": text + src}, "continuation.plumb"
        )
        if set(claims) != expected:
            raise ValueError(name)
        for key, r in claims.items():
            if (
                r["disposition"].get("outcome", {}).get("outcome")
                != "conditional_result"
            ):
                raise ValueError((key, r["disposition"]))
        print(name, len(claims), flush=True)
        return [
            [
                kind,
                s,
                k,
                name,
                str(sum(t.startswith(f"{kind}_{s}_{k}_") for t in expected)),
                digest,
            ]
            for kind, s, k, _, _ in group
        ]

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = [r for group in pool.map(check, enumerate(groups)) for r in group]
    path = args.out / "high_native.csv"
    if args.replay:
        with path.open() as f:
            original = list(csv.reader(f))[1:]
        if rows != [r for r in original if not args.selected or r[2] in FOCUS]:
            raise ValueError("changed high receipts")
    elif args.selected:
        raise ValueError("selected only during replay")
    else:
        write(path, "kind sample model project claims body_sha256", rows)


if __name__ == "__main__":
    run(options(parse))
