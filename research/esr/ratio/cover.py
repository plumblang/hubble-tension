"""Cover sets of rejected specifications by larger parameter boxes. No passage by inheritance."""

import csv
from collections import defaultdict
from dataclasses import replace

from scipy.optimize import nnls

from family import blocks, corners, fit, lower, matrix
from joint import Bench
from releases import MODELS, options, write

# isort: split
from monotone import Form, MixedPool


def parent(m):
    return (
        "p" + str(m.root)
        if isinstance(m, Form)
        else m.label.split("_")[0] + f"_{m.n:02d}"
    )


def groups(b, g, tag, rows):
    sets = defaultdict(list)
    pool = MixedPool(g.z)
    for row in rows:
        if row["data"] != tag or row["result"] != "separated":
            continue
        m = MODELS[row["model"]]
        k = float(row["limit"])
        if m.label == "selfpower":
            _, _, x, chi = fit(m, g, pool)
            lb, w = lower(m, g, x, chi, k)
            yield m, [m.label], lb, w
        else:
            sets[parent(m)].append(m)

    def evaluate(m):
        # Constructs separating vectors only. They are independently
        # checked over each continuous box in the proof run.
        if isinstance(m, Form):
            _, _, x, cost = fit(m, g, pool)
        else:
            rays = matrix(m, g.z) @ corners(m)
            alpha, res = nnls(g.W @ rays, g.W @ g.y, maxiter=2000)
            x = rays @ alpha
            cost = res**2
        if cost <= k:
            return -1.0, None
        return lower(m, g, x, cost, k)

    if sets:
        yield from parents(sets, evaluate, k, tag)


def parents(sets, evaluate, k, tag):
    for key, entries in sets.items():
        cache = {}
        pending = sorted(entries, key=lambda m: (-len(m.support), m.support))
        while pending:
            template = pending[0]

            def obtain(support, cache=cache, template=template):
                idx = tuple(sorted(support))
                if idx not in cache:
                    m = replace(template, support=idx)
                    cache[idx] = (m, *evaluate(m))
                return cache[idx]

            S = set(template.support)
            others = {j for x in pending for j in x.support} - S

            def priority(j, S=S, pending=pending):
                return -sum(set(m.support).issubset(S | {j}) for m in pending), j

            for j in sorted(others, key=priority):
                if obtain(S | {j})[1] > k + 1e-5:
                    S.add(j)
            m, lb, w = obtain(S)
            if lb <= k + 1.0e-6:
                raise ValueError((tag, key, S, lb))
            covered = [v.label for v in pending if set(v.support) <= S]
            pending = [v for v in pending if v.label not in covered]
            yield m, covered, lb, w


def run(b):
    with (b.args.out / "family.csv").open() as f:
        data = list(csv.DictReader(f))
    records, contents = [], []
    for key, g in blocks(b):
        start = len(records)
        for m, cover, lb, w in groups(b, g, key, data):
            records.append(
                [
                    key,
                    m.label,
                    len(cover),
                    lb,
                    *[format(e, ".17g") for e in w],
                    *([""] * (8 - len(w))),
                ]
            )
            contents.extend([[key, c, m.label] for c in cover])
        print(
            key,
            len(records) - start,
            "boxes",
            sum(r[1].startswith("p") for r in records[start:]),
            "root boxes",
            flush=True,
        )
    write(
        b.args.out / "separators.csv",
        "data family count lower " + " ".join(f"w{i}" for i in range(8)),
        records,
    )
    write(b.args.out / "certificates.csv", "data model family", contents)


if __name__ == "__main__":
    run(Bench(options()))
