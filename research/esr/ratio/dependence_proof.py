"""Certificate generation for correlation-agnostic boxes, separated from simulated diagnostics."""

import copy
import csv
from collections import defaultdict

import numpy as np

from cover_proof import covering
from dependence import FIDS, REF, SPEED, box, collections
from family import blocks
from family_proof import claim, coefficients, head, linear
from joint import Bench
from releases import MODELS, options

# isort: split
from monotone import Form
from render import literal
from resolution import extra, proof


def table(args, name, label):
    with (args.out / (name + ".csv")).open() as f:
        yield from (
            r
            for r in csv.DictReader(f)
            if r["data" if name == "bend_drop" else "group"] == label
        )


def preamble(args, label, obs, g, q):
    txt = """-- Each released marginal has a two-sided Gaussian interval. The single
-- q is rounded up after dividing the tail budget by the number of rows.
-- No appeal to independence. Bounds on positive D_H/r_d are rounded out.
-- Check w applied to the model is negative everywhere, and its minimum
-- on the observation box is positive. For a root law the variable is
-- (20 / (D_H/r_d))^p. For Bernstein it is (D_H/r_d)/20. Scaling cancels.
"""
    txt += head() + f"def radius = {literal(q)}\n"
    raw = list(table(args, "marginal_box", label))
    for j, (o, r) in enumerate(zip(obs, raw, strict=True)):
        if (
            int(r["index"]) != j
            or float(r["low"]) != g.lo[j]
            or float(r["high"]) != g.hi[j]
            or float(r["q"]) != q
        ):
            raise ValueError("marginal bounds")
        txt += f"def l_{j} = {literal(g.lo[j])}\ndef u_{j} = {literal(g.hi[j])}\n"
        a, b = f"l_{j}", f"u_{j}"
        if o.inverse:
            a, b = (f"({literal(SPEED)}/({literal(FIDS)}*{v}))" for v in (b, a))
        yy, v = literal(o.y), literal(o.variance)
        txt += claim(
            f"marginal_{j}",
            f"""l_{j}>0 and u_{j}>l_{j} and {v}>0
    and {a}<{yy} and {b}>{yy}
    and ({yy}-{a})^2>=radius^2*{v} and ({b}-{yy})^2>=radius^2*{v}""",
            "exact_rational",
        )
    return txt


def fixed(g, name):
    m = MODELS[name]
    r = m.evaluate(g.z, m.box()[0])[0]
    i, j = np.argmax(g.lo / r), np.argmin(g.hi / r)
    x, y = [f"(1+{literal(g.z[t])})" for t in (i, j)]
    if name == "cubic":
        return claim(
            "exclude_cubic",
            " and ".join(
                f"l_{i}^2*{x}^2*({h}^2-1+{x}) > u_{j}^2*{y}^2*({h}^2-1+{y})"
                for h in (40, 110)
            ),
            "exact_rational",
        )

    def inverse(x):
        return {"constant": "1", "coast": x, "selfpower": f"exp({x}*ln({x})/2)"}[name]

    return claim("exclude_" + name, f"l_{i}*{inverse(x)} > u_{j}*{inverse(y)}")


def power(args, label, g, axis):
    txt = ""
    for row in table(args, "power_examples", label):
        tag = "without" if int(row["omit_lya"]) else "with"
        a, p = map(literal, [row["amplitude"], row["exponent"]])
        y = []
        for z, mu, v in zip(axis.z, axis.y, np.diag(axis.cov), strict=True):
            if tag == "without" and z == 2.33:
                continue
            y.append(f"({a}*exp(-{p}*ln(1+{literal(z)}))-{literal(mu)})^2/{literal(v)}")
        extra = ""
        if tag == "without":
            (k,) = (
                float(d["point95"])
                for d in table(args, "bend_drop", label)
                if d["removed"] == "2.33"
            )
            extra = f" and score_without < {literal(k)}"
        txt += f"def score_{tag} = " + " +\n    ".join(y) + "\n"
        c = float(row["chi2"])
        txt += claim(
            f"power_{tag}",
            f"{literal(c - 1e-5)} < score_{tag} and score_{tag} < {literal(c + 1e-5)}"
            + extra,
        )
    (flag,) = [
        r for r in table(args, "marginal_fit", label) if r["model"] == "powerlaw"
    ]
    a, p = map(literal, [flag["amplitude"], flag["p1"]])
    terms = [f"0.5 <= {p} and {p} <= 5 and {a} > 0"]
    for j, z in enumerate(g.z):
        f = f"({a}*exp(-{p}/2*ln(1+{literal(z)})))"
        terms.append(f"l_{j}<{f} and {f}<u_{j}")
    return txt + claim("allowed_power", " and\n    ".join(terms))


def source(args, label, obs, axis):
    g, q = box(obs)
    txt = preamble(args, label, obs, g, q)
    txt += power(args, label, g, axis)
    roots = defaultdict(list)
    for r in table(args, "marginal_members", label):
        roots[r["family"]].append(r["model"])
    results = {r["model"]: r["result"] for r in table(args, "marginal_fit", label)}
    if set(results) != set(MODELS) or not set(results.values()) <= {
        "witness",
        "outside",
        "fixed",
        "affine",
    }:
        raise ValueError("incomplete")
    if sorted(c for v in roots.values() for c in v) != sorted(
        k for k, v in results.items() if v == "outside"
    ):
        raise ValueError("cover mismatch")
    for k, v in results.items():
        if v in {"fixed", "affine"}:
            txt += fixed(g, k)
    weights = defaultdict(dict)
    for r in table(args, "marginal_vectors", label):
        key, j = r["model"], int(r["index"])
        if j in weights[key]:
            raise ValueError("duplicate")
        weights[key][j] = float(r["w"])
    if set(roots) != set(weights):
        raise ValueError("missing vector")
    known = set()
    for name, members in roots.items():
        m = covering(name, members)
        tab = weights[name]
        zz = g.z[list(tab)]
        w = [literal(t) for t in tab.values()]
        terms = []
        for j, val in tab.items():
            if isinstance(m, Form):
                limit = ("u_" if val > 0 else "l_") + str(j)
                x = f"({literal(REF)}/{limit})^{m.root}"
            else:
                limit = ("l_" if val > 0 else "u_") + str(j)
                x = f"({limit}/{literal(REF)})"
            terms.append(f"({literal(val)})*{x}")
        txt += coefficients(m, known)
        txt += claim("family_" + name, linear(m, w, zz) + " < 0")
        txt += claim("data_" + name, " + ".join(terms) + " > 0", "exact_rational")
    return txt


def run(args):
    b = Bench(args)
    axis = dict(blocks(b))
    for tag, obs in collections(b):
        print(tag, flush=True)
        a = copy.copy(args)
        a.scratch = args.scratch / tag
        proof(
            a,
            "bands.plumb",
            source(args, tag, obs, axis.get(tag)),
            "bands_" + tag + ".csv",
        )


if __name__ == "__main__":
    run(options(extra))
