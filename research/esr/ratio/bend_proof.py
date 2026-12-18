"""Plumb certificates for the numerical half of the simultaneous shape bound."""

import csv

from family import blocks
from joint import Bench
from ratio_proof import claim
from releases import options

# isort: split
from render import literal
from resolution import extra, proof


def source(args):
    b = Bench(args)
    data = dict(blocks(b))
    text = """-- t=ln(1+z), h=D_H/r_d. Each row of a test is the inequality
-- h_j <= exp(cap) * [b/(a+b) exp(-a*s) h_i + a/(a+b) exp(b*s) h_k],
-- a=t_j-t_i, b=t_k-t_j. The weighted geometric mean is at most
-- this arithmetic mean for every real s. Nonnegative sums preserve it.
-- Test against one unknown amplitude, Gaussian errors, diagonal C.
-- Check w.y>0 and (w.y)^2 > K w.C.w. All logs and exponentials enclosed.
def beta(x) = ln(1+x)
def lhs(a,b,s,c) = b/(a+b)*exp(c-a*s)
def rhs(a,b,s,c) = a/(a+b)*exp(c+b*s)
def cubic_s(x,h) = 1 + x/(2*(h^2-1+x))
"""
    text += claim(
        "cubic_derivative",
        """forall x in [1,3.5], forall h in [40,110],
    2*(h^2-1+x)^2*deriv(x,cubic_s(x,h)) == h^2-1""",
        "exact_symbolic",
    )
    text += claim(
        "small_cubic",
        """forall x in [1,3.5], forall h in [40,110],
    x/(2*(h^2-1)) < 0.0011 and h^2-1 > 0""",
    )
    with (args.out / "bend_support.csv").open() as f:
        allrows = list(csv.DictReader(f))
    with (args.out / "bend.csv").open() as f:
        fits = list(csv.DictReader(f))
    for nr, r in enumerate(fits):
        tag, key, rule = r["data"], r["test"], r["rule"]
        g = data[tag]
        tt = [f"beta({literal(z)})" for z in g.z]
        ws = [[] for _ in g.z]
        spec = f"{tag}_{rule}_{key}"
        nz = []
        for j, t in enumerate(allrows):
            if (t["data"], t["test"], t["rule"]) != (tag, key, rule):
                continue
            a, h, c = [int(t[field]) for field in "ijk"]
            if not a < h < c:
                raise ValueError("order")
            d, e = f"a{j}", f"b{j}"
            s, w = literal(t["exponent"]), literal(t["weight"])
            val = literal(r["bound"])
            cap = {
                "constant": "0",
                "s_prime": f"{val}*{d}*{e}/2",
                "s_difference": f"{val}*{d}*{e}/({d}+{e})",
                "drift": f"2*{val}",
            }[key]
            text += f"def {d} = {tt[h]}-{tt[a]}\ndef {e} = {tt[c]}-{tt[h]}\n"
            nz.append(f"{d}>0 and {e}>0 and {w}>0")
            ws[a].append(f"(-{w})*lhs({d},{e},{s},{cap})")
            ws[h].append(w)
            ws[c].append(f"(-{w})*rhs({d},{e},{s},{cap})")
        means, variances = [], []
        for u, v in enumerate(ws):
            k = f"w{nr}_{u}"
            text += f"def {k} = " + (" + ".join(v) or "0") + "\n"
            means.append(f"{k}*{literal(g.y[u])}")
            variances.append(f"{k}^2*{literal(g.cov[u, u])}")
        text += f"def y{nr} = " + " + ".join(means) + "\n"
        text += f"def cov{nr} = " + " + ".join(variances) + "\n"
        check = " and ".join(nz)
        if key == "s_prime":
            check += f" and {val} > 0.0011"
        text += claim(
            spec,
            f"""{check}
    and y{nr}>0 and cov{nr}>0 and y{nr}^2 > {r["budget"]}*cov{nr}""",
        )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "bend.plumb", source(args), "bend_proof.csv")
