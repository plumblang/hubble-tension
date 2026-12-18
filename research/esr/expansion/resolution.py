"""Compile the analytic clock separation and the conditional decision bound."""

import csv
from fractions import Fraction as F
import json
from math import comb, factorial

import certificate
from audits import call
from observations import options, unique, write
from render import horner, literal


def on_cell(polynomial, j, cells):
    # p((j+t)/cells) as Bernstein coefficients on t in [0,1].
    n = len(polynomial) - 1
    local = [
        sum(
            v * comb(k, i) * F(j ** (k - i), cells**k)
            for k, v in enumerate(polynomial)
            if k >= i
        )
        for i in range(n + 1)
    ]
    return [
        sum(v * F(comb(k, i), comb(n, i)) for i, v in enumerate(local[: k + 1]))
        for k in range(n + 1)
    ]


def positive(name, poly, cells):
    n = len(poly) - 1
    output = []
    for j in range(cells):
        weights = on_cell(poly, j, cells)
        eps = F(1, 10**7)
        if min(weights) <= eps:
            raise ValueError((name, j, float(min(weights))))
        parts = [literal(eps)]
        for i, value in enumerate(weights):
            terms = [literal((value - eps) * comb(n, i))]
            if i:
                terms.append(f"u^{i}")
            if n - i:
                terms.append(f"(1-u)^{n - i}")
            parts.append(" * ".join(terms))
        key = f"{name}_cell_{j}"
        expr = "\n    + ".join(parts)
        output.append(f"""def {key}(u) = {expr}
claim {key}_same: forall t in [0,1], {key}(t) == {name}(({j}+t)/{cells})
  expect conditional_result
  by exact_symbolic
claim {key}_positive: forall t in [0,1], {key}(t) > 0
  expect conditional_result
  by interval_enclosure
""")
    return "\n".join(output)


def history(tag, q):
    # u = z / 2.5. Divide q by u+2/5 to integrate d ln(1+z).
    a = F(2, 5)
    f = q.copy()
    quotient = []
    while len(f) > 1:
        x = f.pop()
        quotient.append(x)
        f[-1] -= a * x
    primitive = horner([c / (i + 1) for i, c in enumerate(quotient[::-1])])
    dq = [i * v for i, v in enumerate(q) if i]
    slope = [-y - a * x for y, x in zip([0, *dq], [*dq, 0], strict=True)]
    rest = [2 * r - s for r, s in zip(q, slope, strict=True)]
    output = f"""
-- u=z/2.5, q=H0/H. The logarithmic rate slope is d/q.
def q_{tag}(u) = {horner(q)}
def d_{tag}(u) = {horner(slope)}
def gap_{tag}(u) = 2*q_{tag}(u) - d_{tag}(u)
claim slope_{tag}: forall u in [0,1],
    d_{tag}(u) == -(u+0.4) * deriv(u,q_{tag}(u))
  expect conditional_result
  by exact_symbolic
def area_{tag}(u) = u * {primitive}
def remainder_{tag} = {literal(f[0])}
claim integrand_{tag}: forall u in [0,1],
    q_{tag}(u) == (u+0.4) * deriv(u,area_{tag}(u)) + remainder_{tag}
  expect conditional_result
  by exact_symbolic
def duration_{tag} = time_scale * (area_{tag}(0.88) - area_{tag}(0.72)
    + remainder_{tag} * ln(3.2 / 2.8))
"""
    return (
        output
        + positive("q_" + tag, q, 1)
        + positive("d_" + tag, slope, 1)
        + positive("gap_" + tag, rest, 8)
    )


def content(out):
    h, amp, qs = certificate.pair(out)
    a, b = map(certificate.power, qs)
    series = " + ".join(
        literal(F((-1) ** i, 2**i * factorial(i) * (2 * i + 1))) + f" * r2^{i}"
        for i in range(1, 9)
    )
    return f"""-- Two late, flat histories. Same H0, zero point, and c/(H0 rd)={float(amp)}.
-- The external covariance certificate bounds d^2 under independent Gaussian
-- blocks by 0.5 (candles) + 0.7 (clocks) + 9.3 (ruler). No precision prior.
def time_scale = (1 / ({literal(h)} * (1 km/s/Mpc))) / 1 Gyr
{history("short", a)}
{history("long", b)}
claim separated: duration_short > 0.54234 and duration_short < 0.54236
    and duration_long > 0.63415 and duration_long < 0.63417
    and duration_long - duration_short > 0.09
  expect conditional_result
  by interval_enclosure

-- With common Gaussian covariance the equal-prior error is Phi(-d/2).
-- The even Taylor truncation through order 8 of exp(-x) bounds it above
-- for x >= 0. Integrate that polynomial from zero to r with x = t^2/2.
def r2 = (0.5 + 0.7 + 9.3) / 4
def upper_area = sqrt(r2/(2*pi)) * (1 + {series})
claim error_floor: 0.5 - upper_area > 0.05
  expect conditional_result
  by interval_enclosure
"""


def extra(p):
    from pathlib import Path

    p.add_argument("--binary", type=Path, required=True)
    p.add_argument("--scratch", type=Path, required=True)
    p.add_argument("--replay", action="store_true")


def proof(args, name, text, table):
    root = args.scratch.resolve()
    root.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve()
    src = root / name
    receipt = root / "proof" / "receipt.json"
    if args.replay:
        if src.read_text() != text:
            raise ValueError("changed pair")
    else:
        if any(root.iterdir()):
            raise ValueError("use an empty directory")
        src.write_text(text)
        call(root, binary, "lock", ".")
        call(root, binary, "check", src.name, "--locked", "--offline", "--out", "proof")
    call(root, binary, "lock", "--check", ".")
    call(root, binary, "replay", receipt, "--target", src.name, "--offline")
    doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
    rows = []
    for k, v in doc["body"]["findings"].items():
        if v["disposition"].get("outcome", {}).get("outcome") != "conditional_result":
            raise ValueError((k, v["disposition"]))
        rows.append([k, doc["envelope"]["body_sha256"]])
    path = args.out / table
    if args.replay:
        with path.open() as f:
            if list(csv.reader(f))[1:] != rows:
                raise ValueError("changed proofs")
    else:
        write(path, "claim body_sha256", rows)
    print("claims", len(rows))


if __name__ == "__main__":
    args = options(extra)
    proof(args, "resolution.plumb", content(args.out), "resolution.csv")
