"""Refit Tables I and II and cross-fit the union. All scores are in nats."""

import argparse
import ast
import csv
from pathlib import Path
import re
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import least_squares
from inputs import HERE, fetch, recover, tree_costs, write, load

RANKS = {
    "CC": {
        1: "coast",
        2: "stretch",
        3: "exponential",
        4: "powerlaw",
        5: "cubic",
        39: "lcdm",
        84: "fluid",
    },
    "SN": {
        1: "selfpower",
        2: "stretch",
        3: "exponential",
        4: "indexpower",
        5: "doubleexp",
        37: "lcdm",
        96: "fluid",
    },
}
# Parameter seeds locate the reported branches. They are not priors.
SEEDS = dict(
    lcdm=[3500, 1700],
    coast=[4000],
    stretch=[4800, 0.19],
    exponential=[1600, 0.32],
    powerlaw=[4000, 1.9],
    cubic=[4000],
    selfpower=[5000],
    indexpower=[5100, 0.8],
    doubleexp=[1800, 1.14],
    fluid=[3300, 1700, 3],
)


def models():
    # Translate only the elementary real expressions used in models.plumb.
    funcs = {}
    for line in (HERE / "pilot" / "models.plumb").read_text().splitlines():
        if not line or line.startswith("--"):
            continue
        name, args, body = re.fullmatch(r"def (\w+)\((.+)\) = (.+)", line).groups()
        tree = ast.parse(body.replace("^", "**"), mode="eval")
        for node in ast.walk(tree):
            if not isinstance(
                node,
                (
                    ast.Expression,
                    ast.BinOp,
                    ast.Name,
                    ast.Load,
                    ast.Call,
                    ast.Constant,
                    ast.Mult,
                    ast.Add,
                    ast.Sub,
                    ast.Pow,
                ),
            ):
                raise ValueError(body)
            if isinstance(node, ast.Call) and (
                not isinstance(node.func, ast.Name) or node.func.id not in {"ln", "exp"}
            ):
                raise ValueError(body)
        code = compile(tree, "models.plumb", "eval")

        def evaluate(x, p, code=code, keys=args.split(", ")[1:]):
            return eval(
                code,
                {"__builtins__": {}, "ln": np.log, "exp": np.exp, "x": x},
                dict(zip(keys, p, strict=True)),
            )

        funcs[name] = evaluate
    return funcs


LOG = models()


def rate(name, x, p):
    return np.exp(0.5 * LOG[name](x, p))


class Sample:
    def __init__(self, cache, remap=False):
        (z, self.h, self.s), self.sn, self.cov = load(cache, remap)
        self.ccx = 1 + z
        # Only the symmetric part of the inverse contributes to r^T C^-1 r.
        inv = np.linalg.inv(self.cov)
        self.white = np.linalg.cholesky((inv + inv.T) / 2).T.copy()
        x = self.sn["zHD"] + 1
        nx = int(np.ceil(np.ptp(x) / 0.02))
        self.grid = np.unique(
            np.r_[
                np.linspace(1, x.min(), 10),
                np.linspace(x.min() + 0.02, x.max() + 0.02, nx),
                x,
            ]
        )
        self.ix = np.searchsorted(self.grid, x)
        self.x = x
        self.survey = (self.sn["IDSURVEY"] == 57).astype(float)

    def mu(self, name, p):
        chi = cumulative_trapezoid(
            np.exp(-0.5 * LOG[name](self.grid, p)), self.grid, initial=0
        )
        return 5 * np.log10(299792.458 * self.x * chi[self.ix]) + 25

    def residual(self, data, name, p, step=0.0, zero=0.0):
        if data == "CC":
            return (rate(name, self.ccx, p) - self.h) / self.s
        return self.white @ (
            self.mu(name, p) + step * self.survey + zero - self.sn["MU_SH0ES"]
        )

    def fit(self, data, name, offset=False):
        seed = np.log(SEEDS[name])

        def residual(q):
            return self.residual(
                data, name, np.exp(q[: len(seed)]), q[-1] if offset else 0.0
            )

        fits = []
        for q in (seed, seed + 0.04, seed - 0.04):
            r = least_squares(
                residual,
                np.r_[q, 0.0] if offset else q,
                jac="3-point",
                ftol=2e-13,
                xtol=2e-13,
                gtol=1e-10,
            )
            if not r.success or not np.isfinite(r.cost):
                raise RuntimeError((name, r.message))
            fits.append(r)
        best = min(fits, key=lambda r: r.cost)
        if max(r.cost - best.cost for r in fits) > 1e-5:
            raise ValueError(f"Different optima {name}")
        return np.exp(best.x[: len(seed)]), best.cost, (best.x[-1] if offset else 0.0)


def mdl(residual, p, h=0.0005):
    # Five-point second differences in fractional *linear* coordinates yield theta_i^2 I_ii.
    def nll(v):
        r = residual(p * (1 + v))
        return r @ r / 2

    weights = np.array([-1, 16, -30, 16, -1])
    curvature = np.array(
        [
            weights @ [nll(i * d) for i in range(-2, 3)] / (12 * h * h)
            for d in np.eye(len(p)) * h
        ]
    )
    if not np.all(curvature >= 12):
        raise ValueError("ESR zero-parameter rule needed")
    return 0.5 * np.log(curvature / 3).sum()


def fit_tables(sample, cache, out, offline):
    scores = recover(cache, out)
    trees = tree_costs(cache, offline, out)
    with (out / "shortlist.csv").open() as f:
        lookup = {(r["data"], int(r["rank"])): r for r in csv.DictReader(f)}
    rows, cross, fits = [], [], {}
    for data in ("CC", "SN"):
        for name in LOG:
            p, nll, _ = sample.fit(data, name)
            fits[data, name] = p
            params = [*p, *([""] * (3 - len(p)))]
            cross.append([data, name, *params, nll, rate(name, 1, p)])
            for rank, model in RANKS[data].items():
                if model != name:
                    continue
                r = lookup[data, rank]
                code = trees[int(r["reported_k"]), r["expression"]]

                def residual(v):
                    return sample.residual(data, name, v)

                param = mdl(residual, p)
                if abs(param - mdl(residual, p, 0.001)) > 0.001:
                    raise ValueError("Unstable curvature")
                terms = np.array([nll, code, param, nll + code + param])
                published = scores[data, rank]
                delta = terms - published
                diff = p - np.array([float(r[f"a{i}"]) for i in range(len(p))])
                rows.append(
                    [
                        data,
                        rank,
                        name,
                        *terms,
                        *published,
                        *delta,
                        *diff,
                        *([""] * (3 - len(p))),
                    ]
                )
    write(
        out / "parity.csv",
        "data rank model nll tree params total paper_nll paper_tree paper_params paper_total delta_nll delta_tree delta_params delta_total delta_a delta_b delta_d",
        sorted(rows),
    )
    write(out / "fits.csv", "data model a b d nll H0", cross)
    return fits


def arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    fetch(args.cache, args.offline)
    return args


if __name__ == "__main__":
    args = arguments()
    fit_tables(Sample(args.cache), args.cache, args.out, args.offline)
