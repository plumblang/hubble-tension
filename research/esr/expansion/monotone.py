"""Secondary grammar of increasing powers of sums. See monotone.md."""

from dataclasses import dataclass, replace
import csv
from functools import lru_cache
from itertools import combinations
from math import comb

import numpy as np
from scipy.integrate import quad

from histories import T, W, Evaluator, ZMAX, menu
from observations import options, write, K
from search import Study, PANELS, FOLDS
from validation import omitted

ROOTS = (1, 2, 3, 4)
SIZES = (1, 2, 3, 9)
ATOMS = [
    "(1+z)^3-1",
    "sqrt(1+z)-1",
    "z",
    "(1+z)^2-1",
    "ln(1+z)^2",
    "ln(1+z)",
    "z/(1+z)",
    "(z/(1+z))^2",
    "exp(z/(1+z))-1",
]
Names = ("des", "des_step", "des_late", "des_late_step", "pp", "des_only")
X64, W64 = np.polynomial.legendre.leggauss(64)
T64 = (1 + X64) / 2
W64 = W64 / 2


def atoms(z):
    t = z / (1 + z)
    x = 1 + z
    return np.stack(
        [
            x**3 - 1,
            np.sqrt(x) - 1,
            z,
            x**2 - 1,
            np.log1p(z) ** 2,
            np.log1p(z),
            t,
            t**2,
            np.expm1(t),
        ],
        axis=-1,
    )


@lru_cache(maxsize=4)
def stencil(pixels, order):
    z = np.frombuffer(pixels, dtype=float)
    nodes, weights = (T64, W64) if order == 64 else (T, W)
    u = np.log1p(z)
    v = u[:, None] * nodes
    return atoms(z), atoms(np.expm1(v)), (u[:, None] * weights) * np.exp(v)


@dataclass(frozen=True)
class Form:
    root: int
    support: tuple

    @property
    def label(self):
        return "p" + str(self.root) + "_" + "".join(str(i + 1) for i in self.support)

    def box(self):
        count = len(self.support)
        start = (
            self.root
            * 0.48
            / (np.array([3.0, 0.5, 1, 2, 1, 1, 1, 1, 1])[list(self.support)] * count)
        )
        return (
            np.r_[40.0, np.zeros(count)],
            np.r_[110.0, np.full(count, 50.0)],
            np.r_[70.0, start],
        )

    def code(self):
        return np.log(len(ROOTS) * len(SIZES) * comb(len(ATOMS), len(self.support)))

    def evaluate(self, z, theta):
        z = np.atleast_1d(z).astype(float)
        if np.any(~np.isfinite(z)) or not np.all((z >= 0) & (z <= ZMAX)):
            raise ValueError("outside late domain")
        if not np.all(np.isfinite(theta)) or theta[0] <= 0 or min(theta[1:]) < 0:
            raise ValueError("invalid parameters")
        a, b, w = stencil(z.tobytes(), 64)
        c = np.zeros(9)
        c[list(self.support)] = theta[1:]
        p = -1 / self.root
        return (1 + a @ c) ** p, np.sum(w * (1 + b @ c) ** p, axis=1)

    def elapsed(self, theta, lo=1.8, hi=2.2):
        z = lo + (hi - lo) * T
        return K * (hi - lo) / theta[0] * (W @ (self.evaluate(z, theta)[0] / (1 + z)))

    def native(self, theta):
        from render import literal

        terms = " + ".join(
            f"{literal(b)} * ({ATOMS[j]})"
            for b, j in zip(theta[1:], self.support, strict=True)
        )
        return f"""  def kernel(z) = 1 + {terms}
  override def r(z) = 1 / kernel(z)^(1 / {self.root})
  def integrand(z,t) = 3 * t^2 * r(z * t^3)
  override def radial(z) = z / 8 * sum(i in range(0,4), sum(w in gauss_legendre_8,
      w["weight"] * integrand(z,(2 * i + 1 + w["node"]) / 8)))
"""


def forms():
    return {
        m.label: m
        for size in SIZES
        for group in combinations(range(len(ATOMS)), size)
        for root in ROOTS
        for m in [Form(root, group)]
    }


class MixedPool(Evaluator):
    def at(self, m):
        if not isinstance(m, Form):
            return super().at(m)
        key = (m.support,)
        if key not in self.cache:
            a, b, w = stencil(self.z.tobytes(), 32)
            self.cache[key] = a[:, m.support].copy(), b[:, :, m.support].copy(), w
        a, b, w = self.cache[key]
        p = -1 / m.root
        zero = np.zeros(len(a))

        def values(t):
            x = 1 + a @ t[1:]
            y = 1 + b @ t[1:]
            r = x**p
            wi = w * y**p
            dr = np.column_stack([zero, (p * r / x)[:, None] * a])
            dI = np.column_stack([zero, np.einsum("ij,ijk->ik", p * wi / y, b)])
            return r, wi.sum(axis=1), dr, dI

        return values


def panel_for(study, name):
    base, _, fold = name.partition("_omit_")
    p = study.panel(replace(PANELS[base], omit=fold))
    p.pool = MixedPool(p.pool.z)
    return p


def table(row):
    m = row.model
    h, *b = row.theta
    return [
        m.label,
        row.chi,
        row.sn,
        row.clocks,
        row.bao,
        len(row.theta),
        2 * m.code(),
        row.score,
        row.intercept,
        row.offset,
        row.amp[0] if len(row.amp) else "",
        row.nfev,
        row.gradient,
        "|".join(map(str, row.active)),
        format(h, ".17g"),
        *[format(c, ".17g") for c in b],
        *([""] * (9 - len(b))),
    ]


def solve(p, m, data=None):
    r = p.fit(m, data=data, limit=500)
    if not r.ok:
        r = p.fit(m, r.theta, data=data, limit=2000)
    if not r.ok:
        raise ValueError(("no convergence", m))
    return r


def selection(fits):
    offered = list(fits.values())
    return {
        "raw": min(offered, key=lambda r: r.chi),
        "score": min(offered, key=lambda r: r.score),
        "full": min((r for r in offered if len(r.theta) == 10), key=lambda r: r.chi),
        "nested": fits["p2_1"],
    }


def loaded(out, p, name):
    grammar = forms()
    with (out / "roots" / (name + ".csv")).open() as src:
        for r in csv.DictReader(src):
            model = grammar.pop(r["model"])
            theta = np.array(
                [float(r["h"])]
                + [float(r["b" + str(j)]) for j in range(1, int(r["k"]))]
            )
            fit = p.result(model, theta)
            if abs(fit.chi - float(r["chi2"])) > 1e-5:
                raise ValueError("stale monotone result")
            yield fit
    if grammar:
        raise ValueError("missing form")


def check(p, r):
    m = r.model
    exact = p.sn.direct(m, r.theta)[0]
    cc = p.cc
    rr = m.evaluate(cc.z, r.theta)[0]
    clocks = np.linalg.norm(cc.W @ (r.theta[0] / rr - cc.y)) ** 2
    geometry = 0.0
    if p.bao:
        b = p.bao
        inv, d = m.evaluate(b.z, r.theta)
        g, _ = b.prediction(inv, d, inv[:, None], d[:, None])
        geometry = np.linalg.norm(b.block.W @ (g * r.amp[0] - b.block.y)) ** 2
    gap = max(abs(r.sn - exact), abs(r.clocks - clocks), abs(r.bao - geometry))
    if gap > 1e-5:
        raise ValueError(("quadrature or interpolation drift", m, gap))
    return gap


def run(study):
    out = study.args.out
    folder = out / "roots"
    folder.mkdir(exist_ok=True)
    records = []
    quality = []
    pred = []
    keys = set()
    names = [*Names, *[a + "_omit_" + b for a in ("des", "des_step") for b in FOLDS]]
    for name in names:
        p = panel_for(study, name)
        ref = p.fit(menu()["lcdm"])
        fits = {key: solve(p, m) for key, m in forms().items()}
        if abs(ref.chi - fits["p2_1"].chi) > 1e-6:
            raise ValueError("nested control disagrees")
        chosen = selection(fits)
        keys.update(r.model.label for r in chosen.values())
        write(
            folder / (name + ".csv"),
            "model chi2 sn clocks bao k discrete Q intercept step amp nfev gradient at_bound h "
            + " ".join("b" + str(i) for i in range(1, 10)),
            (table(r) for r in fits.values()),
        )
        gaps = [check(p, r) for r in fits.values()]
        for k, r in chosen.items():

            def integrand(z):
                return (
                    1 + atoms(np.asarray(z))[list(r.model.support)] @ r.theta[1:]
                ) ** (-1 / r.model.root)

            distance = quad(integrand, 0, ZMAX)[0]
            if (
                abs(distance - r.model.evaluate([ZMAX], r.theta)[1][0]) > 1e-8
                or not r.physical[0]
            ):
                raise ValueError("monotone integral")
            records.append(
                [
                    name,
                    k,
                    r.model.label,
                    r.chi,
                    r.chi - ref.chi,
                    r.score - ref.score,
                    len(r.active),
                    r.theta[0],
                    r.model.elapsed(r.theta),
                ]
            )
        quality.append(
            [
                name,
                len(fits),
                max(gaps),
                fits["p2_1"].chi - ref.chi,
                sum(len(r.active) > 0 for r in fits.values()),
            ]
        )
        print(
            name,
            [
                (
                    k,
                    r.model.label,
                    round(r.chi - ref.chi, 3),
                    round(r.score - ref.score, 3),
                )
                for k, r in chosen.items()
            ],
            flush=True,
        )
    for name in names[len(Names) :]:
        base, _, fold = name.partition("_omit_")
        p = panel_for(study, name)
        full = panel_for(study, base)
        fits = {r.model.label: r for r in loaded(out, p, name)}
        ref = omitted(full, p.fit(menu()["lcdm"]), fold, p)[0]
        chosen = selection(fits)
        for rule, r in {
            **chosen,
            **{"post_" + key: fits[key] for key in sorted(keys)},
        }.items():
            cost, n, *_ = omitted(full, r, fold, p)
            pred.append([base, fold, rule, r.model.label, cost, ref, cost - ref, n])
    write(
        out / "monotone.csv",
        "panel criterion model chi2 above_lcdm delta_Q at_bounds H0 dt_Gyr",
        records,
    )
    write(
        out / "monotone_checks.csv",
        "panel forms max_score_error nested_difference touched_bound",
        quality,
    )
    write(
        out / "monotone_folds.csv",
        "panel omit rule model conditional_chi2 lcdm_chi2 difference n",
        pred,
    )


if __name__ == "__main__":
    run(Study(options()))
