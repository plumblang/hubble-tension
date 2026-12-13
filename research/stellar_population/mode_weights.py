"""What individual and anchor weights remove the shared abundance term?"""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import numpy as np
from scipy.optimize import linprog

import metal_covariance as mc
import sharp_weights as sw
from balance import packed_weights

c = mc.c
require = c.require
HEADER = "id row host sign period colour metal offset count share weight price"
CASES = ("exposure", "cap", "anchor")


@dataclass(frozen=True)
class Problem:
    name: str
    stars: list
    a: np.ndarray
    b: np.ndarray
    goal: np.ndarray
    groups: np.ndarray
    counts: np.ndarray


def program(name, panel, steps):
    require(name in CASES, "unknown objective")
    extra = name == "anchor"
    labels = sw.GROUPS + (("N4258",) if extra else ())
    stars = [
        (i, labels.index(h), 1 if h in sw.GROUPS[:9] else -1, p, k, z, int(steps[i]))
        for i, (h, p, k, z) in sorted(panel.rows.items())
        if h in labels
    ]
    n = len(stars)
    groups = np.array([r[1] for r in stars])
    counts = np.bincount(groups)
    require(tuple(counts) == sw.COUNTS + ((443,) if extra else ()), "unexpected groups")
    host = np.array(
        [[int(g == j) for g in groups] for j in range(len(labels))], dtype=object
    )
    shares = [F(x, 100) for x in sw.PERCENT]
    controls = host[9:]
    if extra:
        shares = shares[:9] + [F(1)]
        controls = controls.sum(0, keepdims=True)
    moments = np.array([[s * v for v in m] for _, _, s, *m in stars], dtype=object).T
    if name == "exposure":
        goal = moments[-1].copy()
        moments = moments[:-1]
    elif extra:
        goal = host[-1].copy()
    else:
        goal = np.zeros(n, dtype=object)
    a = np.vstack([host[:9], controls, moments])
    b = np.array(shares + [F(0)] * len(moments), dtype=object)
    return Problem(name, stars, a, b, goal, groups, counts)


def propose(p):
    n = len(p.stars)
    a = p.a.astype(float)
    scales = [sw.UNIT, 100, sw.UNIT] + ([] if p.name == "exposure" else [mc.GRID])
    a[-len(scales) :] /= np.array(scales)[:, None]
    b = p.b.astype(float)
    g = p.groups
    floors = (g[:, None] == g[None, :]) / (20 * p.counts[g, None])
    eye = np.eye(n)
    upper = float(sw.CAP)
    if p.name == "cap":
        opt = linprog(
            np.r_[np.zeros(n), 1.0],
            np.vstack([np.c_[floors - eye, np.zeros(n)], np.c_[eye, -np.ones(n)]]),
            np.zeros(2 * n),
            np.c_[a, np.zeros(len(a))],
            b,
            bounds=(0, 1),
        )
        require(opt.success, "no cap proposal")
        upper = opt.x[-1]
    else:
        goal = p.goal.astype(float) / (mc.GRID if p.name == "exposure" else 1)
        opt = linprog(goal, floors - eye, np.zeros(n), a, b, bounds=(0, upper))
        require(opt.success, "no weight proposal")
    x = opt.x[:n]
    return np.abs(x - floors @ x) < 1e-8, np.abs(x - upper) < 1e-8


def solve(matrix, rhs):
    scales = [math.lcm(*(F(x).denominator for x in row)) for row in matrix]
    basis = np.array(
        [[int(x * s) for x in row] for row, s in zip(matrix, scales, strict=True)],
        dtype=object,
    )
    z = c.exact_solve(basis, [y * s for y, s in zip(rhs, scales, strict=True)])
    require(all(matrix @ z == rhs), "bad rational solution")
    return z


def increments(matrix, p, left):
    # Eliminating an active floor adds the same vector to each column of that host.
    result = matrix.copy()
    for j, n in enumerate(p.counts):
        group = p.groups == j
        bound = group & left
        den = int(20 * n - bound.sum())
        add = matrix[:, bound].sum(1) * F(1, den)
        result[:, group] += add[:, None]
    return result


def verify(p, x, price, t):
    g = p.groups
    share = np.array([sum(x[g == j]) for j in range(len(p.counts))], dtype=object)
    low = np.array([share[j] / int(20 * p.counts[j]) for j in g], dtype=object)
    require(t > 0 and (p.name == "cap" or t == sw.CAP), "wrong cap")
    require(min(share) > 0 and all(low <= x) and max(x) <= t, "weight outside bounds")
    require(all(p.a @ x == p.b), "lost moment or share")
    residual = p.goal - p.a.T @ price
    multipliers = increments(residual[None, :], p, x == low)[0]
    require(
        all((multipliers <= 0) | (x == low)) and all((multipliers >= 0) | (x == t)),
        "invalid dual signs",
    )
    negative = sum(q for q in multipliers if q < 0)
    if p.name == "cap":
        require(negative == -1 and price @ p.b == t, "unproved cap")
        value = t
    else:
        value = p.goal @ x
        require(price @ p.b + t * negative == value, "duality gap")
    return value, share, multipliers


def certify(p, left, right):
    cap = p.name == "cap"
    free = ~(left | right)
    require(
        not any(left & right) and free.sum() + int(cap) == len(p.b),
        "invalid basis size",
    )
    adjusted = increments(np.vstack([p.a, p.goal]), p, left)
    basis = adjusted[:, free]
    if cap:
        basis = np.column_stack([basis, adjusted[:, right].sum(1)])
        basis[-1, -1] = F(1)
    target = p.b if cap else p.b - sw.CAP * adjusted[:-1, right].sum(1)
    solution = solve(basis[:-1], target)
    theta = solve(basis[:-1].T, basis[-1])
    t = solution[-1] if cap else sw.CAP
    x = np.zeros(len(p.stars), dtype=object)
    x[free] = solution[:-1] if cap else solution
    x[right] = t
    for j, n in enumerate(p.counts):
        inside = p.groups == j
        subset = inside & left
        x[subset] = sum(x[inside]) / int(20 * n - subset.sum())
    value, shares, dual = verify(p, x, theta, t)
    return x, theta, value, shares, dual


def select(values):
    result = "0"
    for j, value in reversed(list(enumerate(values, 1))):
        result = f"if h == {j} then ({value}) else " + result
    return result


def pack(p, x, theta, value, shares, dual):
    from string import Template

    n = len(p.stars)
    anchor = p.name == "anchor"
    exposure = p.name == "exposure"
    cap = p.name == "cap"
    target = theta[:9]
    host = [*target, *([theta[9]] * 3 if anchor else theta[9:11])]
    moments = list(theta[10 if anchor else 11 :])
    if exposure:
        moments.append(F(0))
    surcharge = [
        sum(max(F(0), j) for j in dual[p.groups == g]) / int(20 * k)
        for g, k in enumerate(p.counts)
    ]
    require(len(moments) == 4 and len(host) == len(shares), "wrong multiplier count")
    _, denom = packed_weights([*host, *moments, *surcharge, *dual])
    _, norm = packed_weights([*x, *shares])
    rows = []
    for (i, g, s, a, b, z, t), w, r in zip(p.stars, x, dual, strict=True):
        rows.append(
            [
                f"r{i}",
                i,
                g + 1,
                s,
                a,
                b,
                z,
                t,
                int(p.counts[g]),
                int(shares[g] * norm),
                int(w * norm),
                int(r * denom),
            ]
        )

    def each(statement):
        return " and\n    ".join(
            statement.replace("@", str(j + 1)) for j in range(len(host))
        )

    if exposure:
        quantity = (
            "Minimize the signed loading on the original 515 stars under a 1/30 cap."
        )
        objective = "exposure"
        bounds = "922.3695438 < optimum < 922.3695439"
        rejected = "0"
    elif cap:
        quantity = "Set the signed loading to zero and minimize the common cap on the original 515 stars."
        objective = "cap"
        bounds = "0.07082853108 < optimum < 0.07082853109"
        rejected = "1/20"
    else:
        quantity = "Require zero loading and a 1/30 cap. Allow the control shares to vary and minimize the NGC 4258 share on 958 stars."
        objective = "share(12)/norm"
        bounds = "0.17428959095 < optimum < 0.17428959096"
        rejected = "0.17"
    source = Template((c.HERE / "mode_weights.plumb.in").read_text()).substitute(
        n=n,
        description=quantity,
        norm=norm,
        denom=denom,
        cap=f"{value.numerator}/{value.denominator}" if cap else "1/30",
        share=select([int(v * norm) for v in shares]),
        price=select([int(y * denom) for y in host]),
        shift=select([int(y * denom) for y in surcharge]),
        numbers=select(p.counts),
        control="100*price(10)" if anchor else "20*price(10)+80*price(11)",
        control_shares="share(10)+share(11)+share(12) == norm and price(10) == price(11) and price(11) == price(12)"
        if anchor
        else "5*share(10) == norm and 5*share(11) == 4*norm",
        objective=objective,
        groups=each("count_rows(@) == number(@)"),
        shares=each("amount(@) == share(@)"),
        floors=each("positive(@) == 20*number(@)*floor_price(@)"),
        exposure="exposure > 0" if exposure else "exposure == 0",
        goal='i["sign"]*i["offset"]'
        if exposure
        else ('if i["host"] == 12 then 1 else 0' if anchor else "0"),
        **dict(
            zip(
                ("period", "colour", "metal", "offset"),
                [int(v * denom) for v in moments],
                strict=True,
            )
        ),
        bound="negative == -denom and charge == cap"
        if cap
        else "charge+cap*negative/denom == optimum",
        interval=bounds,
        rejected=rejected,
    )
    return rows, source


def stage(work, p, certificate, replay):
    rows, source = pack(p, *certificate)
    name = "mode_" + p.name
    path = work / (name + ".plumb")
    folder = work / "data"
    content = c.packed(HEADER, rows)
    if not replay:
        folder.mkdir(parents=True)
        path.write_text(source)
        (folder / "stars.csv").write_text(content)
        c.axis(
            folder,
            "stars_axis",
            [r[0] for r in rows],
            "contrast.design",
            "Dimensionless",
        )
    require(path.read_text() == source, "unreviewed mode weight program")
    require((folder / "stars.csv").read_text() == content, "changed mode weights")
    return name


def statistics(p, x, v):
    chosen = [r[0] for r in p.stars]
    w = x.astype(float) * np.array([r[2] for r in p.stars])
    sd = math.sqrt(float(w @ v[np.ix_(chosen, chosen)] @ w))
    return math.sqrt(float(x @ x)), sd


def run(binary, root, r22, work, replay):
    panel, v, steps = mc.run(binary, root, r22, work / "loading", replay)
    for name in CASES:
        p = program(name, panel, steps)
        proof = certify(p, *propose(p))
        case = stage(work / name, p, proof, replay)
        checks = c.verify_run(work / name, binary, root, case, replay)
        require(len(checks) == 10, "wrong mode weight check count")
        norm, sd = statistics(p, proof[0], v)
        value = proof[2] / (mc.GRID if name == "exposure" else 1)
        print(
            f"{name} minimum {float(value):.13f}   norm {norm:.9f}   proxy SD {sd:.9f} mag"
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    exe = shutil.which(args.plumb)
    if not exe:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(exe).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.work.resolve(),
        args.replay,
    )
