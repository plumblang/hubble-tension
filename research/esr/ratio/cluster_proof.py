"""Check fixed Plumb histories against the mock-derived DR1 loss surfaces."""

import re
from textwrap import dedent

import numpy as np

from checks import expansion, literal
from cluster_fit import SETS, Q, baseline, linear, proposals, surfaces, table
from joint import MAIN, Bench
from peaks import OM
from ratio_proof import claim
from releases import EXP, MODELS, options
from shared_proof import run as verify_shared

# isort: split
from resolution import extra, proof


def functions(tag, model, theta, render=expansion):
    defs = dedent(render(model, theta)).replace("override def ", "def ")
    names = re.findall(r"\bdef (\w+)", defs)
    pattern = r"\b(" + "|".join(names + ["h"]) + r")\b"
    return f"def {tag}_h = {literal(theta[0])}\n" + re.sub(pattern, tag + r"_\1", defs)


def reference(out, data):
    row = table(out / "cluster_convention.csv")[2]
    z, v = [literal(float(row[k])) for k in ("z", "DV_fid")]
    text = """-- Empirical development thresholds. No published confidence level.
-- Input reductions, approximate reference distances, interpolation, mock
-- transfer, reconstruction and effective redshifts are external premises.
-- The original witnesses and new refits each have their own fixed A.\n-- The transverse reference distance uses the original quadrature directly.
import std.cosmology.flrw (E_flat)
import std.math.quadrature (gauss_legendre_8)

def tile(u,v,ll,hl,lh,hh) = (1-u)*((1-v)*ll+v*lh) + u*((1-v)*hl+v*hh)
"""
    (fluid,) = [
        s
        for s in (EXP / "native/models.plumb").read_text().splitlines()
        if s.startswith("def fluid(")
    ]
    text += fluid + "\n" + functions("fid", MODELS["lcdm"], [70, OM])
    text += f"def grid_scale = {literal(row['amplitude'])}\n"
    text += claim(
        "reference_scale",
        f"(grid_scale - {v} / ({z}*fid_r({z})*fid_radial({z})^2)^(1/3))^2 < 1/100000000000000000000",
    )
    for g in data:
        r, d = baseline(g.z)
        z = literal(g.z)
        text += f"def base_r_{g.tag} = {literal(r.item())}\ndef base_d_{g.tag} = fid_radial({z})\n"
        text += claim(
            "reference_" + g.tag,
            f"(base_r_{g.tag} - fid_r({z}))^2 + (base_d_{g.tag} - {literal(d.item())})^2 < 1/1000000000000000000000000",
        )
    return text


def cell(tag, g, rows, sets=SETS):
    z = literal(g.z)
    name = tag + "_" + g.tag
    u, v = name + "_u", name + "_v"
    x, y = name + "_x", name + "_y"
    a, b = [float(rows[0][k]) for k in ["parallel", "transverse"]]
    i, j = linear(a)[0], linear(b)[0]
    coords = ", ".join(map(literal, g.grid[i : i + 2, j : j + 2].T.flatten()))
    text = f"""
def {u} = {tag}_amplitude * {tag}_r({z}) / (grid_scale * base_r_{g.tag})
def {v} = {tag}_amplitude * {tag}_radial({z}) / (grid_scale * base_d_{g.tag})
def {x} = 200 * ({u} - {literal(Q[i])})
def {y} = 200 * ({v} - {literal(Q[j])})
def {name}_loss = tile({x}, {y}, {coords})
"""
    clauses = [
        f"0 < {x} and {x} < 1 and 0 < {y} and {y} < 1",
        f"({u} - {literal(a)})^2 < 1/1000000000000000000",
        f"({v} - {literal(b)})^2 < 1/1000000000000000000",
        f"({name}_loss - {literal(rows[0]['loss'])})^2 < 1/100000000000000",
    ]
    for row in rows:
        sign = {"within": "<", "outside": ">"}[row["outcome"]]
        n = len(sets[row["panel"]])
        if float(row["cut"]) != g.cuts[n]:
            raise ValueError("changed limit")
        clauses.append(f"{name}_loss {sign} {literal(g.cuts[n])}")
    return text + claim(name + "_limits", "\n    and ".join(clauses))


def refits(out, prefix="cluster"):
    for r in table(out / (prefix + "_refit.csv")):
        if r["result"] != "witness":
            continue
        theta = np.array(
            [float(r[k]) for k in ["h", *[f"p{i}" for i in range(1, 13)]] if r[k]]
        )
        yield r["panel"], r["sample"], r["model"], theta, float(r["amplitude"])


def original(out):
    for sample in MAIN:
        for _, k, _, t, A in proposals(out, sample):
            if A is not None:
                yield "previous", sample, k, t, A


def source(out):
    data = list(surfaces(out))
    text = reference(out, data)
    for profiles, filename in [
        (original, "cluster_anchors"),
        (refits, "cluster_rechecked"),
    ]:
        lines = table(out / (filename + ".csv"))
        used = 0
        for kind, sample, k, t, A in profiles(out):
            tag = kind + "_" + sample + "_" + k
            text += functions(tag, MODELS[k], t)
            text += f"def {tag}_amplitude = {literal(A)}\n"
            for g in data:
                panels = {
                    p
                    for p, tags in SETS.items()
                    if g.tag in tags and (kind == "previous" or kind == p)
                }
                if not panels:
                    continue
                rows = [
                    r
                    for r in lines
                    if (r["model"], r["sample"], r["tracer"]) == (k, sample, g.tag)
                    and r["panel"] in panels
                ]
                if (
                    len(rows) != len(panels)
                    or {r["panel"] for r in rows} != panels
                    or not all(
                        np.isclose(A, float(r["A"]), rtol=1e-9, atol=0) for r in rows
                    )
                ):
                    raise ValueError("anchor selection")
                text += cell(tag, g, rows)
                used += len(rows)
        if used != len(lines):
            raise ValueError("missing check")
    return text


def flags(p):
    extra(p)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--shared", action="store_true")


if __name__ == "__main__":
    args = options(flags)
    if args.shared:
        verify_shared(
            Bench(args), lambda b, _: refits(b.args.out), "cluster_shared", parts=4
        )
    else:
        proof(args, "clusters.plumb", source(args.out), "cluster_checks.csv")
