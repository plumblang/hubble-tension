"""Check the rate graph by extremal products, explicit simultaneous witnesses and cycles."""

from dataclasses import replace
from itertools import combinations, pairwise
from math import exp

from scipy.stats import norm

from radial_network import (
    FIDS,
    RANGES,
    SPEED,
    TARGET,
    Graph,
    bands,
    cycle,
    inputs,
    label,
    panels,
)
from ratio_proof import claim
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Conditional on the published radial entries and their response
-- at the effective redshift. The logarithmic slope of H
-- lies in [0,2] almost everywhere, with log H absolutely continuous.
-- Use arbitrary positive scale per reduction or one shared BAO ruler.
-- Direct BAO rate coordinates are H*r_d/r_fid. Clock scale is free
-- for this ratio. Contrasts invert within-reduction Gaussian pairs.
-- Across reductions no likelihoods or variances are added.
-- Check witnesses by substitution in every inequality, without
-- certifying the search. A path multiplies upper bounds on positive
-- ratios. A product below one on a closed path rules out every rate.
-- The quantile construction, overlap and estimator transfer are external.
"""
MODES = ("free", "common", "contrasts")
EXACT = "exact_rational"


def accepted(k, s):
    return claim(k, s, EXACT)


def contrast(q, r, c, t):
    # Polynomial in the positive ratio x with leading coefficient a.
    a = f"({lit(r.value)}^2-{t}^2*{lit(r.sd)}^2)"
    b = f"({lit(q.value)}*{lit(r.value)}-{t}^2*({lit(c)}))"
    d = f"({lit(q.value)}^2-{t}^2*{lit(q.sd)}^2)"
    return a, b, d


def polynomial(p, u):
    a, b, c = p
    return f"({a}*({u})^2 - 2*{b}*({u}) + {c})"


def witness(key, sets, cov, mode, t, g, origin):
    # Move strictly inside every edge to absorb decimal rendering,
    # then check those printed values exactly against the original limits.
    inner = Graph(g.z, [replace(e, length=e.length - 1e-10) for e in g.edges])
    if inner.d is None:
        raise ValueError("cannot exhibit witness")
    vals = inner.witness(label(origin))
    X = {v: lit(exp(y)) for v, y in zip(g.keys, vals, strict=True)}
    text = ""

    def h(z):
        return X[label(z)]

    for j, (z, u) in enumerate(pairwise(g.z)):
        text += accepted(
            f"{key}_slope_{j}",
            f"0 < {h(z)} and {h(z)} < {h(u)} and {h(u)}*(1+{lit(z)})^2 < {h(z)}*(1+{lit(u)})^2",
        )
    for readings in sets:
        panel = readings[0].panel
        if mode == "contrasts":
            for p, q in combinations(readings, 2):
                coeff = contrast(p, q, cov[panel, p.i, q.i], t)
                r = f"{h(p.z)}/{h(q.z)}" if p.direct else f"{h(q.z)}/{h(p.z)}"
                text += accepted(
                    f"{key}_{panel}_{p.i}_{q.i}", polynomial(coeff, r) + " < 0"
                )
        else:
            anchor = X[
                "ruler" if mode == "common" and panel != "bc03" else "scale_" + panel
            ]
            for r in readings:
                pred = f"{h(r.z)}/{anchor}" if r.direct else f"{anchor}/{h(r.z)}"
                if r.direct and panel != "bc03":
                    pred += f"*{lit(SPEED)}/{lit(FIDS)}"
                text += accepted(
                    f"{key}_{panel}_{r.i}",
                    f"{anchor}>0 and ({pred}-{lit(r.value)})^2 < {t}^2*{lit(r.sd)}^2",
                )
    return text, f"{h(TARGET[0])}/{h(TARGET[1])}"


def product(key, g, indices, readings, cov, t):
    text = ""
    pieces = []
    for j, row in enumerate(indices):
        e = g.edges[row]
        s = e.source
        if s == "max_slope":
            v = f"((1+{e.head[1:]})/(1+{e.tail[1:]}))^2"
        elif s == "min_slope":
            v = "1"
        elif "/" in s:
            p, q = [readings[w] for w in s.split("/")]
            coeff = contrast(p, q, cov[p.panel, p.i, q.i], t)
            a, b, _ = coeff
            v = lit(exp(e.length) + 1e-10)
            text += accepted(
                f"{key}_outer_{j}",
                f"{a}>0 and {a}*{v}>{b} and {polynomial(coeff, v)}>0",
            )
            src, dst = (q, p) if p.direct else (p, q)
            if (label(src.z), label(dst.z)) != (e.tail, e.head):
                raise ValueError("contrast orientation")
        else:
            p = readings[s[:-1]]
            direct = (p.direct and s[-1] == "+") or (not p.direct and s[-1] == "-")
            if (e.head if direct else e.tail) != label(p.z):
                raise ValueError("marginal orientation")
            v = f"({lit(p.value)}{s[-1]}{t}*{lit(p.sd)})"
            if p.direct and p.panel != "bc03":
                v = f"({v}*{lit(FIDS)}/{lit(SPEED)})"
            if s[-1] == "-":
                text += accepted(f"{key}_positive_{j}", v + ">0")
                v = f"(1/{v})"
        pieces.append("(" + v + ")")
    if any(g.edges[r].head != g.edges[s].tail for r, s in pairwise(indices)):
        raise ValueError("broken path")
    return text, "*".join(pieces)


def source(a):
    data, cov = inputs(a.out)
    index = {q.key: q for values in data.values() for q in values}
    sets = dict(panels(data))
    text = HEADER
    for team in ("all", "remove_pair", "remove_neighbourhood", "bc03"):
        sample = sets[team]
        for mode in MODES if team == "all" else ("free", "contrasts"):
            key = team + "_" + mode
            n, q, _, _, build = bands(sample, cov, mode, RANGES["bounded"])
            p = norm.isf(0.025 / n)
            t = lit(p)
            g = build(p)
            for name, (i, j), x in zip(
                ("min", "max"), [TARGET, TARGET[::-1]], g.interval(TARGET), strict=True
            ):
                tag = key + "_" + name
                witness_text, value = witness(tag, sample, cov, mode, t, g, i)
                t1, t2 = label(i), label(j)
                path = g.path(t1, t2)
                if (g.edges[path[0]].tail, g.edges[path[-1]].head) != (t1, t2):
                    raise ValueError("wrong pair")
                bound_text, bound = product(tag, g, path, index, cov, t)
                text += witness_text + bound_text
                text += accepted(
                    tag + "_attained", f"({value} - {lit(x)})^2 < 0.0000001^2"
                )
                expr = "1/(" + bound + ")" if name == "min" else bound
                text += accepted(
                    tag + "_limit", f"(({expr}) - {lit(x)})^2 < 0.0000001^2"
                )
            if team == "all":
                low = q - 1.0e-5
                bad = build(low)
                path = cycle(bad)
                if bad.edges[path[0]].tail != bad.edges[path[-1]].head:
                    raise ValueError("open cycle")
                tmp, value = product(key + "_cycle", bad, path, index, cov, lit(low))
                text += tmp + accepted(key + "_impossible", value + " < 1")
                high = q + 1.0e-5
                text += witness(
                    key + "_possible",
                    sample,
                    cov,
                    mode,
                    lit(high),
                    build(high),
                    TARGET[0],
                )[0]
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "network.plumb", source(a), "radial_network_checks.csv")
