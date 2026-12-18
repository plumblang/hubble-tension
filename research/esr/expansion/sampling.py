"""What the DES panel cannot sample, even with its predicted means known exactly."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from age_shape import read
from finite_clock import windows
from histories import menu
from monotone import forms
from observations import K, options, write
from search import Study

# Work in x = 1+z. The point and its reconstructed window are alternatives.
L, P, MID, R, H = 2.484, 2.8, 2.965, 3.2, 3.33
U, V = [z + 1 for z in windows()["table_factor"][:2]]
# Split an atom at the clock into the two one-sided limits.
KNOTS = np.array([L, P, U, MID, MID, V, R, H])
LEFT = np.arange(len(KNOTS)) <= 3
SPAN = np.log(R / P)
MODES = ("omit", "point", "window")


@dataclass(frozen=True)
class Section:
    h: float
    left: float
    mid: float
    right: float
    radial: float
    window: float
    target: float

    @property
    def scale(self):
        return 1000 * K / self.h

    @classmethod
    def sample(cls, model, theta):
        z = np.array([L, MID, H]) - 1
        g, area = model.evaluate(z, theta)
        h = theta[0]
        return cls(
            h,
            *g,
            area[-1] - area[0],
            model.elapsed(theta, U - 1, V - 1) * h / K,
            model.elapsed(theta) * 1000,
        )


def selected(out):
    models = {**menu(), **forms()}
    passed = {(r["panel"], r["model"]) for r in read(out, "age_matches")}
    for panel in ("des", "des_step"):
        for path, prefix in (("fits/", "p"), ("roots/", "b")):
            for row in read(out, path + panel):
                label = row["model"]
                if (panel, label) not in passed:
                    continue
                passed.remove((panel, label))
                params = [float(row[prefix + str(j)]) for j in range(1, int(row["k"]))]
                theta = np.r_[float(row["h"]), params]
                yield panel, label, Section.sample(models[label], theta)
    if passed:
        raise ValueError("unmatched fit")


def check_sampling(study):
    obs = study.bao
    z = 1 + obs.z
    inside = (z > L) & (z < H)
    roles = {"bao.d_m_over_r_d", "bao.d_h_over_r_d"}
    if inside.any() or any(set(obs.role[z == x]) != roles for x in (L, H)):
        raise ValueError("changed distance endpoints")
    if max(study.sn["des"].z) + 1 >= L or max(z) > H:
        raise ValueError("unexpected radial operator")
    high = study.cc.z[1 + study.cc.z >= L]
    if list(high) != [1.965] or not L < P < U < MID < V < R < H:
        raise ValueError("unexpected clock")


def clipped(x, start, end):
    return np.log(np.clip(x, start, end) / start)


# Active sets for these data. A solution is accepted only with nonnegative
# masses and a matching envelope over the entire continuous support.
BASES = {
    ("omit", -1): ((1, 7), (0, 1)),
    ("omit", 1): ((0, 6),),
    ("point", -1): ((1, 4, 7), (0, 1, 4)),
    ("point", 1): ((0, 3, 6),),
    ("window", -1): ((0, 1, 5), (1, 5, 7)),
    ("window", 1): ((0, 2, 6),),
}


def moments(section, mode):
    a, b = section.left, section.right
    values = [a - b, section.radial - b * (H - L)]
    if mode == "point":
        values.append(a - section.mid)
    elif mode == "window":
        values.append(section.window - b * np.log(V / U))
    elif mode != "omit":
        raise ValueError(mode)
    return np.array(values)


def basis(x, left, mode):
    rows = [np.ones_like(x), x - L]
    if mode == "point":
        rows.append(left)
    if mode == "window":
        rows.append(clipped(x, U, V))
    return np.array(rows)


@lru_cache
def certificate(mode, sign, indices):
    t = list(indices)
    m = basis(KNOTS, LEFT, mode)[:, t]
    price = np.linalg.solve(m.T, sign * clipped(KNOTS[t], P, R))

    def slack(x, left):
        return price @ basis(x, left, mode) - sign * clipped(x, P, R)

    # On a differentiable segment the derivative is constant + b/x.
    smallest = min(slack(KNOTS, LEFT))
    for x, y in zip(KNOTS[:-1], KNOTS[1:], strict=True):
        if x == y:
            continue
        b = -sign if P <= x and y <= R else 0
        if mode == "window" and U <= x and y <= V:
            b += price[2]
        if price[1] and x < -b / price[1] < y:
            smallest = min(smallest, slack(-b / price[1], y <= MID))
    if smallest < -1e-13:
        raise ValueError("failed continuous envelope", mode, sign, indices, smallest)
    return m, price, smallest


def monotone(section, mode, sign):
    rhs = moments(section, mode)
    for indices in BASES[mode, sign]:
        m, price, _ = certificate(mode, sign, indices)
        w = np.linalg.solve(m, rhs)
        if min(w) < 0:
            continue
        mass = np.zeros(len(KNOTS))
        mass[list(indices)] = w
        t = mass @ clipped(KNOTS, P, R)
        if np.max(np.abs(m @ w - rhs)) > 1e-13 or abs(t - sign * (rhs @ price)) > 1e-13:
            raise ValueError("failed moment test")
        return section.scale * (section.right * SPAN + t), mass
    raise ValueError("new active set needed", section, mode, sign)


def generate(study):
    check_sampling(study)
    out = study.args.out
    rows, dual = [], []
    for (mode, sign), options_ in BASES.items():
        for indices in options_:
            _, price, gap = certificate(mode, sign, indices)
            dual.append(
                [
                    mode,
                    sign,
                    "k" + "".join(map(str, indices)),
                    *price[:2],
                    price[2] if len(price) > 2 else 0,
                    gap,
                ]
            )
    for panel, label, section in selected(out):
        for mode in MODES:
            for sign in (-1, 1):
                value, masses = monotone(section, mode, sign)
                rows.append(
                    [panel, label, mode, sign, *vars(section).values(), value, *masses]
                )
    write(
        out / "sampling.csv",
        "panel model operator sign h left mid right radial window centre_Myr edge_Myr "
        "a p u cminus cplus v r b",
        rows,
    )
    write(
        out / "sampling_envelopes.csv",
        "operator sign knots intercept slope extra min_slack",
        dual,
    )
    print("monotone sampling edges", len(rows))


if __name__ == "__main__":
    generate(Study(options(), write_overlap=False))
