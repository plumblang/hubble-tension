"""Replay all 27 existing geometry and radial limits for each 57-test witness."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import batched

import numpy as np

from checks import expansion
from cluster_fit import table
from family import blocks
from joint import Bench
from releases import options, write
from ruler_profile import Geometry
from shared_proof import batch

# isort: split
from resolution import extra

SIZE = 14
PANEL = (
    "lcdm",
    "exponential",
    "cpl",
    "fluid",
    "p1_148",
    "p2_17",
    "b4_05_12345",
    "b5_12_123456789abc",
)


def render(m, t):
    text = expansion(m, t)
    if hasattr(m, "root"):
        # Evaluate the same positive power on the real log branch. Expanding
        # exact rational denominators across the whole covariance is costly.
        old = f"1 / kernel(z)^(1 / {m.root})"
        if old not in text:
            raise ValueError("unknown root")
        text = text.replace(old, f"exp(-ln(kernel(z))/{m.root})")
    return text


def points(out):
    for r in table(out / "menu_refit.csv"):
        if r["result"] != "witness":
            continue
        t = np.array(
            [r[k] for k in ["h", *[f"p{i}" for i in range(1, 13)]] if r[k]], float
        )
        yield "menu", r["sample"], r["model"], t, float(r["amplitude"])


def refitted(out):
    for r in table(out / "high_fit.csv"):
        if r["result"] != "within" or r["seed"] == "original":
            continue
        t = np.array(
            [r[k] for k in ["h", *[f"p{i}" for i in range(1, 13)]] if r[k]], float
        )
        yield "continued", r["sample"], r["model"], t, float(r["amplitude"])


def prefix(args):
    return "continued" if args.continuation else "menu"


def split(out, continued=False):
    focus, other = [], []
    for item in refitted(out) if continued else points(out):
        (focus if item[2] in PANEL else other).append(item)
    yield tuple(focus)
    yield from batched(other, SIZE)


def geometry(b):
    geom = Geometry(b)
    limits = {
        r["data"]: float(r["limit"])
        for r in table(b.args.out / "family.csv")
        if r["model"] == "lcdm"
    }
    for k, g in blocks(b):
        idx = np.searchsorted(geom.z, g.z)
        if not np.array_equal(geom.z[idx], g.z):
            raise ValueError("redshift alignment")
        geom.tests.append(("radial_" + k, g, idx, limits[k]))
    return geom


def verify(args, label, job):
    items = list(enumerate(split(args.out, args.continuation)))
    if args.selected:
        items = items[:1]

    def evaluate(item):
        j, group = item
        name = f"{prefix(args)}_{label}_{j:02d}"
        data = job(group, name)
        print(name, len(data), flush=True)
        return data

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        data = [r for part in pool.map(evaluate, items) for r in part]
    return data


def run(b):
    args = b.args
    geom = geometry(b)

    def job(group, name):
        return batch(b, geom, lambda _b, _g: group, name, render)

    data = verify(args, "geo", job)
    path = args.out / (prefix(args) + "_native.csv")
    if args.replay:
        with path.open() as f:
            old = list(csv.reader(f))[1:]
        if [r for r in old if not args.selected or r[2] in PANEL] != [
            [format(v, ".10g") if isinstance(v, float) else v for v in row]
            for row in data
        ]:
            raise ValueError("changed comparisons")
    elif args.selected:
        raise ValueError("selected only during replay")
    else:
        write(path, "kind sample model test result lower upper sha256", data)


def parse(p):
    extra(p)
    p.add_argument("--selected", action="store_true")
    p.add_argument("--continuation", action="store_true")
    p.add_argument("--jobs", type=int, default=2)


if __name__ == "__main__":
    run(Bench(options(parse)))
