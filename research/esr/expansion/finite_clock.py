"""Replace the highest-z point by its reconstructed two-bin operator, or omit it."""

import csv
import io
import numpy as np
from scipy.linalg import solve

from fitting import Panel
from histories import T, W, menu
from leverage import OLDER, LOW, HIGH
from monotone import MixedPool, forms
from observations import HERE, K, options, pinned, write
from search import Study, PANELS


def windows():
    data = pinned(HERE.parent / "chronometry/older.csv", OLDER)
    return {
        r["reconstruction"]: tuple(float(r[k]) for k in ("low_z", "high_z", "z_factor"))
        for r in csv.DictReader(io.StringIO(data.decode()))
        if r["reconstruction"] in ("figure", "table_factor")
    }


class Finite:
    def __init__(self, cc, interval):
        self.keep = cc.z != 1.965
        (self.index,) = np.flatnonzero(~self.keep)
        if cc.y[self.index] != 186.5:
            raise ValueError("different clock")
        a, b, c = interval
        self.y, self.W = cc.y, cc.W
        self.z = np.r_[cc.z[self.keep], a + (b - a) * T]
        self.weights = W * (1 + c) / (1 + a + (b - a) * T)

    def intervals(self, theta, r, dr):
        # K dz / [(1+z_factor) dt] from the mean inverse rate, not a rate average.
        avg = np.empty(len(self.y))
        jac = np.empty((len(self.y), len(theta)))
        n = len(self.y) - 1
        avg[self.keep], jac[self.keep] = r[:n], dr[:n]
        avg[self.index], jac[self.index] = self.weights @ r[n:], self.weights @ dr[n:]
        jac *= (-theta[0] / avg**2)[:, None]
        jac[:, 0] += 1 / avg
        return self.W @ (theta[0] / avg), self.W @ jac


def conditional(cc):
    ix = cc.z != 1.965
    c = cc.cov[~ix][:, ix]
    projection = solve(cc.cov[np.ix_(ix, ix)], c.T, assume_a="pos").T
    sigma = np.sqrt((cc.cov[~ix][:, ~ix] - projection @ c.T).item())

    def prediction(model, t):
        pred = t[0] / model.evaluate(cc.z[ix], t)[0]
        return (cc.y[~ix] + projection @ (pred - cc.y[ix])).item(), sigma

    return prediction


def run(a):
    study = Study(a)
    cc = study.cc
    sub = cc.subset(cc.z != 1.965)
    innovation = conditional(cc)
    records = []
    combos = windows()
    if list(combos) != ["figure", "table_factor"]:
        raise ValueError("different baselines")
    grammar = {**menu(), **forms()}
    log_grid = np.linspace(np.log1p(LOW), np.log1p(HIGH), 129)
    for name in ("des", "des_step"):
        base = study.panel(PANELS[name])
        for tag, projection in [("omit", sub)] + [
            (key, Finite(cc, w)) for key, w in combos.items()
        ]:
            panel = Panel(base.sn, projection, base.bao)
            panel.pool = MixedPool(panel.pool.z)
            fitted = []
            for m in grammar.values():
                r = panel.fit(m)
                if not r.ok:
                    r = panel.fit(m, start=r.theta, limit=1000)
                if not r.ok:
                    raise ValueError((name, tag, m.label))
                fitted.append(r)
            ref = next(r for r in fitted if r.model.label == "lcdm")
            print(
                name,
                tag,
                "lowest cost",
                min(fitted, key=lambda r: r.score).model.label,
                "lowest chi2",
                min(fitted, key=lambda r: r.chi).model.label,
                flush=True,
            )
            for r in fitted:
                m, t = r.model, r.theta
                z = np.r_[1.965, np.expm1(log_grid)]
                h = t[0] / m.evaluate(z, t)[0]
                slope = np.diff(np.log(h[1:])) / np.diff(log_grid)
                effective = [
                    K * (hi - lo) / ((1 + f) * m.elapsed(t, lo, hi))
                    for lo, hi, f in combos.values()
                ]
                if tag != "omit":
                    pred = t[0] / m.evaluate(cc.z, t)[0]
                    pred[cc.z == 1.965] = effective[list(combos).index(tag)]
                    if abs(np.linalg.norm(cc.W @ (pred - cc.y)) ** 2 - r.clocks) > 1e-6:
                        raise ValueError("different clock quadrature")
                obs, sd = innovation(m, t)
                records.append(
                    [
                        name,
                        tag,
                        m.label,
                        format(r.chi, ".17g"),
                        r.chi - ref.chi,
                        r.score - ref.score,
                        format(r.sn, ".17g"),
                        format(r.clocks, ".17g"),
                        format(r.bao, ".17g"),
                        r.intercept,
                        r.offset,
                        r.amp.item(),
                        m.elapsed(t),
                        slope.min(),
                        slope.max(),
                        h[0],
                        *effective,
                        obs,
                        sd,
                        *[((v - obs) / sd) ** 2 for v in (h[0], *effective)],
                        *t,
                        *([""] * (13 - len(t))),
                    ]
                )
    write(
        a.out / "finite_clock.csv",
        "panel operator model chi2 delta_chi2 delta_Q sn cc bao mag step A Gyr min_slope max_slope H_point H_figure H_table conditional_centre conditional_sd point_cost figure_cost table_cost h "
        + " ".join("p" + str(i) for i in range(1, 13)),
        records,
    )


if __name__ == "__main__":
    run(options())
