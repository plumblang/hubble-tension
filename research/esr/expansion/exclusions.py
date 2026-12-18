"""Generate interval proofs for whole families outside a DR16 ratio budget."""

import csv
from math import comb, ceil, floor
import tempfile
from pathlib import Path
import numpy as np

from dr16 import extractions, Z
from histories import menu
from monotone import forms, Form, ATOMS
from observations import Library, options, write
from radial import endpoints
from recovery import linear, ratio
from render import coordinate, literal
from resolution import proof, extra


def sections(sources):
    out = {}
    text = """-- R = H(0.698)/H(1.48) = D_H(1.48)/D_H(0.698). All units cancel.
-- Conditional on each DR16 reduction transferring as two Gaussian marginals.
-- f(R) = (y_hi-R y_lo)^2 - 9 Var(y_hi-R y_lo). Outside [L,U] a positive
-- quadratic opening up, with these boundary values and slopes, stays positive.
-- The wide variant uses the largest possible variance for any correlation.
"""
    for block in sources:
        y, c = block.radial()
        s, t = np.sqrt(np.diag(c))
        for wide in (False, True):
            tag = block.name + ("_wide" if wide else "_zero")
            if wide:
                lo, hi = (
                    (y[0] - 3 * s) / (y[1] + 3 * t),
                    (y[0] + 3 * s) / (y[1] - 3 * t),
                )
            else:
                lo, hi = endpoints(y, c, 9)
            L = floor(lo * 1e8) / 1e8
            U = ceil(hi * 1e8) / 1e8
            out[tag] = np.array([L, U])
            a, b = map(literal, y)
            v, w = map(literal, np.diag(c))
            extra_term = f" + 9 * sqrt({v} * {w})" if wide else ""
            text += f"""
def low_{tag} = {literal(L)}
def high_{tag} = {literal(U)}
def leading_{tag} = {b}^2 - 9 * {w}
def middle_{tag} = {a} * {b}{extra_term}
def f_{tag}(r) = leading_{tag} * r^2 - 2 * middle_{tag} * r + {a}^2 - 9 * {v}
def turn_{tag}(r) = leading_{tag} * r - middle_{tag}
claim outside_{tag}:
  leading_{tag} > 0 and f_{tag}(low_{tag}) > 0 and f_{tag}(high_{tag}) > 0
  and turn_{tag}(low_{tag}) < 0 and turn_{tag}(high_{tag}) > 0
  expect conditional_result
  by interval_enclosure
"""
    for i, side in enumerate(("low", "high")):
        tags = sorted(out, key=lambda k: out[k][i])
        terms = " and ".join(f"{side}_{a} < {side}_{b}" for a, b in zip(tags, tags[1:]))
        text += f"""claim order_{side}: {terms}
  expect conditional_result
  by interval_enclosure
"""
    return out, text


def margin(m, bounds):
    lo, hi, start = m.box()
    if m.label in ("constant", "selfpower"):
        v = ratio(m, start)
        return np.array([v - bounds[0], bounds[1] - v])
    b, a = linear(m, bounds)
    return b + np.maximum(a * lo, a * hi).sum(axis=1)


def coefficients(m, known):
    if isinstance(m, Form):
        return ""
    text = ""
    group = m.label.split("_")[0]
    if group not in known:
        known.add(group)
        text += f"def axis_{group}(z) = {coordinate(m.p, '(1+z)')} / {coordinate(m.p, '3.5')}\n"
    for i in range(m.n + 1):
        key = f"{group}_{m.n}_{i}"
        if key in known:
            continue
        known.add(key)
        u = f"axis_{group}(z)"
        factors = [f"{comb(m.n, i)}"]
        if m.p != -1:
            factors.append(f"(1+z)^({-int(2 + 2 * m.p)}/2)")
        if i:
            factors.append(f"{u}^{i}")
        if i < m.n:
            factors.append(f"(1-{u})^{m.n - i}")
        text += f"def term_{key}(z) = " + " * ".join(factors) + "\n"
    return text


def check(m, i, limit):
    sign = "<" if i == 0 else ">"
    z1, z2 = map(literal, Z)
    header = f"claim exclude_{m.label}: "
    if m.label == "constant":
        content = f"1 {sign} {limit}"
    elif m.label == "selfpower":
        content = f"exp(((1+{z1})*ln(1+{z1})-(1+{z2})*ln(1+{z2}))/2) {sign} {limit}"
    else:
        interval = "[0,50]" if isinstance(m, Form) else "[0.02,50]"
        header += "".join(f"forall q{j} in {interval}, " for j in m.support)
        if isinstance(m, Form):
            terms = [f"1 - {limit}^{m.root}"]
            for j in m.support:
                terms.append(
                    f"q{j} * (atom_{j}({z1}) - {limit}^{m.root} * atom_{j}({z2}))"
                )
        else:
            terms = []
            key = m.label.split("_")[0]
            for j in range(m.n + 1):
                name = f"term_{key}_{m.n}_{j}"
                q = f"q{j} * " if j in m.support else ""
                terms.append(f"{q}({name}({z2}) - {limit} * {name}({z1}))")
        content = " +\n    ".join(terms) + f" {sign} 0"
    return (
        header.rstrip()
        + "\n    "
        + content
        + "\n  expect conditional_result\n  by interval_enclosure\n"
    )


def generate(args):
    with (args.out / "eboss_recovery.csv").open() as f:
        failed = {
            r["model"]
            for r in csv.DictReader(f)
            if r["status"] in ("outside_box", "fixed_shape")
        }
    library = Library(args.std)
    limits, text = sections(extractions(library, args.cache))
    text += """
-- Bernstein inverse history weights include (1+z)^(-1-p). Omitted q = 1.
-- For a positive p-th root the equivalent sign is evaluated at R^p.
"""
    for i, atom in enumerate(ATOMS):
        text += f"def atom_{i}(z) = {atom}\n"
    models = {**menu(), **forms()}
    known = set()
    entries = []
    proofs = []
    for key in sorted(failed):
        m = models[key]
        margins = np.array([margin(m, b) for b in limits.values()])
        i = int(np.argmin(margins.min(axis=0)))
        flags = margins[:, i] < -1e-8
        if not flags.any() or any(abs(margins[:, i]) < 1e-8):
            raise ValueError(("unresolved sign", key))
        names = [k for k, flag in zip(limits, flags, strict=True) if flag]
        strict = (min if i == 0 else max)(names, key=lambda k: limits[k][i])
        side = "low" if i == 0 else "high"
        entries.append([key, side, strict, *flags.astype(int)])
        if isinstance(m, Form) or m.n:
            text += coefficients(m, known)
        proofs.append(check(m, i, side + "_" + strict))
    path = args.out / "box_failures.csv"
    header = "model side strictest " + " ".join(limits)
    if args.replay:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / path.name
            write(p, header, entries)
            if p.read_bytes() != path.read_bytes():
                raise ValueError("different box exclusions")
    else:
        write(path, header, entries)
    return text + "\n" + "\n".join(proofs)


if __name__ == "__main__":
    args = options(extra)
    proof(args, "exclusions.plumb", generate(args), "box_checks.csv")
