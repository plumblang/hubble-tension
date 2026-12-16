"""Build the two bounded stellar populations and the residual-test workspace."""

from decimal import Decimal
from pathlib import Path

import numpy as np

import central_check
from crowding_dual import GRID
from crowding_rows import inj, packed, require
from crowding_search import BITS, COUNT
from panel_rows import build as panel

HERE = Path(__file__).resolve().parent
SRC = HERE / "crowding"
WITNESSES = "2ae2a10a5e6d847a59b75295c5f44cb3dedd97c5d1c0fb3650471355b23aaa3f"
SLOPE = 10**10


def witnesses(d, path=SRC / "witnesses.csv"):
    inj.checked(path, WITNESSES)
    table = central_check.rows(path)
    fields = "gain track broad_gain broad".split()
    require(
        len(table) == COUNT
        and all(
            r["id"] == f"r22_{i:04d}" and list(r) == ["id", *fields]
            for i, r in enumerate(table)
        ),
        "population axes",
    )
    result = np.zeros((4, len(d.x)), dtype=np.int64)
    for j, key in enumerate(fields):
        result[j, :COUNT] = [int(r[key]) for r in table]
    for x in result[::2]:
        require(
            all(np.ptp(x[:COUNT][d.groups[:COUNT] == j]) == 0 for j in range(37)),
            "gain varies inside a galaxy",
        )
    require(
        np.all(result[:, :COUNT] > 0) and np.max(result) < 1 << BITS,
        "invalid witness domain",
    )
    return result


def slopes(r22):
    _, _, second, third = inj.population(r22)
    return np.rint(np.array((second, third)) * SLOPE).astype(np.int64)


def data(d, signals, grids, tracks):
    require(GRID == 10**19 and BITS == 44 and SLOPE == 10**10, "unit conversion")
    table = []
    for i, idx in enumerate(d.keep):
        h, p, f, a, b = 0, 0, 0, 0, 0
        if i < COUNT:
            h = int(d.groups[i]) + 1
            p = format(Decimal.from_float(d.x[i, 41]), "f")
            f = d.field[h - 1]
            a, b = tracks[:, i]
        y = format(Decimal.from_float(d.y[i]), "f")
        table.append(
            (f"r22_{idx:04d}", h, p, f, y, *[r[i] for r in grids], a, b, *signals[:, i])
        )
    return packed(
        "id host p potential y t z test second third gain track broad_gain broad", table
    ).encode()


def sources(d, r22, pp, signals, grids, tracks):
    for name, src in (
        ("law", HERE / "central/law.plumb"),
        ("panel", HERE / "panel/panel.plumb.in"),
        ("signals", HERE / "panel/signals.plumb.in"),
        ("residuals", SRC / "residuals.plumb.in"),
        ("diagnostic", SRC / "diagnostic.plumb.in"),
    ):
        yield name + ".plumb", src.read_bytes()
    for name, content in panel(r22, pp).raw():
        if name in ("stars.csv", "tracers.json"):
            yield "data/" + name, content
    for name, content in d.raw():
        yield "data/" + name, content
    yield "data/signals.csv", data(d, signals, grids, tracks)
