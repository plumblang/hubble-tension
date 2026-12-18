"""Profile five independent disk distance intervals under the MCP flow rule."""

from types import SimpleNamespace

import numpy as np

from joint import Bench
from local_light import NAMES, subjects
from releases import MODELS, Library, options, write
from reserve import NONE

# isort: split
from age_disks import interval
from disk_refit import CUT, cost
from external import disks, masers


def hosts(args):
    sample = list(disks(Library(args.std)))
    if len(sample) != 6 or sample[-1][0] != "ngc4258":
        raise ValueError("unexpected disk selection")
    return sample[:-1]


def run(b):
    a = b.args
    sample = hosts(a)
    values = np.array([v for _, v in sample])
    rows, points = [], []
    for law, s, k, t, A in subjects(a):
        m = MODELS[k]
        p = b.panel(s, NONE)
        f = p.result(m, t)
        q = cost(m, t, values)
        lower = upper = ""
        if q > CUT or k in NAMES:
            lower, upper, *_ = interval(SimpleNamespace(r=f, model=m, v=values))
        cases = [("given", t)]
        if q > CUT:
            trial = t.copy()
            trial[0] = np.clip(t[0], lower + 0.00001, upper - 0.00001)
            cases.append(("scale", trial))
        for tag, u in cases:
            y = cost(m, u, values)
            if tag == "scale" and y > CUT:
                raise ValueError("unresolved profile")
            z = p.result(m, u)
            if abs(z.sn - f.sn) > 1.0e-6:
                raise ValueError("absolute SN scale")
            if abs(t[0] - u[0]) > 0:
                original = m.evaluate(np.linspace(0, 2.5, 500), t)
                now = m.evaluate(np.linspace(0, 2.5, 500), u)
                if np.max(abs(np.subtract(original, now))) > 1.0e-10:
                    raise ValueError("shape depends on normalization")
            contact = list(masers(z, sample))
            if abs(sum(v[-1] ** 2 for v in contact) - y) > 1.0e-6:
                raise ValueError("disk inversion")
            for record in contact:
                points.append([law, s, k, tag, *record])
            flow = np.array(
                [
                    sum(v[-2] ** 2 / (v[4] ** 2 + width**2) for v in contact)
                    for width in (150, 350)
                ]
            )
            rows.append(
                [
                    law,
                    s,
                    k,
                    tag,
                    format(u[0], ".17g"),
                    A,
                    lower,
                    upper,
                    y,
                    "inside" if y <= CUT else "conflict",
                    f.chi,
                    z.chi - f.chi,
                    *flow,
                ]
            )
    write(
        a.out / "local_disks.csv",
        "law sample model fit h amplitude lower upper flow outcome training cost flow150 flow350",
        rows,
    )
    write(
        a.out / "local_contacts.csv",
        "law sample model fit disk lo hi velocity error central z projected shift pull",
        points,
    )


if __name__ == "__main__":
    run(Bench(options()))
