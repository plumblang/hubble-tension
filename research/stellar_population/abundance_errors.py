"""Sharp individual-star alias under an explicit uncertainty in abundance."""

import argparse
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import coincidence as c
from geometric import CONTROL, PANEL, responders

require = c.require
STEP = F(15, 1000)
ATOM = -39857295360
UNIT = 1 << c.BITS
Z0 = F(ATOM, UNIT)
CHECKS = (
    ("positional", F("0.048"), F("4.74158880"), F("4.74158881"), F(1)),
    ("q00", F("0.0146"), F("4.61591115"), F("4.61591116"), F(1, 30)),
)


def need(old, corr):
    return max(F(0), c.LOW * corr / (4 * old) - c.BIAS)


def pin_design(panel):
    require(panel.extrema["LMC"] == (Z0, Z0), "need one LMC abundance")
    a, b, d = [panel.rows[i] for i in (3061, 3062, 3063)]
    require(
        a[0] == b[0] == d[0] == "LMC"
        and (a[1] - b[1]) * (a[2] - d[2]) != (a[2] - b[2]) * (a[1] - d[1]),
        "need independent control differences",
    )
    # For any perturbation, each target's abundance hull meets that of screened stars.
    high_control = panel.extrema["N4639"][1] - STEP
    require(
        all(
            panel.extrema[h][1] - STEP > Z0
            and panel.extrema[h][0] + STEP < high_control
            for h in PANEL
        ),
        "no common abundance mean",
    )


def envelope(panel, fields, coefficients):
    require(
        len(fields) == 15 and tuple(coefficients) == c.NAMES,
        "need all fields and assignments",
    )
    pin_design(panel)
    limits = []
    hosts = set(panel.names[:-2])
    expected = responders(fields["potential_0_4"], hosts)
    require(
        len(expected) == 32 and set(PANEL) <= expected and not expected & CONTROL,
        "different attaining layer",
    )
    for w, width in enumerate((F(1), c.WIDTH)):
        for name, data in fields.items():
            _, off, order = c.field_order(panel.names, data, width)
            on = responders(data, hosts, width=width)
            require(
                on == hosts - off
                and not CONTROL & on
                and all(
                    i in PANEL or any(u == i and j in PANEL for u, j in order)
                    for i in on
                ),
                "maximum response not covered by the nine targets",
            )
            for tag, values in coefficients.items():
                require(
                    set(values) == hosts and min(values.values()) > 0,
                    "invalid response weights",
                )
                amount = sum(values[h] for h in on)
                upper = math.ceil((amount + c.ERROR) * 10**8)
                limit = CHECKS[0 if tag == "positional" else 1][3]
                require(F(upper, 10**8) <= limit, "old upper bound exceeded")
                if name == "potential_0_4":
                    require(on == expected, "old layer does not realize this field")
                    for key, _, lo, hi, _ in CHECKS:
                        if tag == key:
                            require(
                                lo < amount - c.ERROR < amount + c.ERROR < hi,
                                "old attaining weight",
                            )
                limits.append(
                    [f"{tag}_{name}_{w}", int(tag != "positional"), w, len(on), upper]
                )
    require(len(limits) == 150, "missing upper bound")
    return expected, limits


def break_ties(panel, denominator=1 << 45):
    # Every old abundance is an integer multiple of 2^-37 dex.
    offsets = {"LMC": F(0)}
    for i, name in enumerate(sorted(set(panel.extrema) - {"LMC"}), 1):
        offsets[name] = F(i, denominator)
    require(
        max(offsets.values()) < min(F(1, UNIT), F(1, 10**10)),
        "shift reaches a grid cell",
    )
    new = {}
    for name, _, _, metal in panel.rows.values():
        coordinate = F(metal, UNIT) + offsets[name]
        require(new.setdefault(coordinate, name) == name, "remaining cross-host tie")
    return offsets


def grid(panel, on):
    rows = []
    for i, (h, p, k, m) in panel.rows.items():
        flag = int(h in on)
        j = round(((F(m, UNIT) - Z0) / STEP - flag) / 2)
        rows.append([f"r{i}", i, int(h == "LMC"), flag, j, m, p, k])
    return rows


def verify_grid(panel, on, rows):
    require(
        len(rows) == panel.size and len({r[1] for r in rows}) == panel.size,
        "incomplete design",
    )
    group = {}
    for label, i, lmc, flag, j, m, p, k in rows:
        h, v, w, z = panel.rows[i]
        require(
            label == f"r{i}"
            and (v, w, z) == (p, k, m)
            and lmc == int(h == "LMC")
            and flag == int(h in on)
            and isinstance(j, int),
            "unmatched lattice point",
        )
        actual = Z0 + STEP * (2 * j + flag)
        require(
            abs(actual - F(m, UNIT)) <= STEP and (not lmc or actual == Z0),
            "abundance error too large",
        )
        sign = 2 * flag - 1
        require(group.setdefault(actual, sign) == sign, "incompatible curve values")
    for _, corr, lo, hi, K in CHECKS:
        require(
            F(0) < corr / hi < corr / lo < F(3, 20)
            and need(hi, corr) > 0
            and 2 * need(lo, corr) <= K * STEP,
            "slope or stellar limit",
        )
        for mass in (lo, hi):
            a = c.LOW * corr / mass
            height = need(mass, corr)
            for x, sign in group.items():
                y_force = (sign + 1) * a / 2 - sign * (height + c.BIAS)
                y_control = a / 2 + sign * (height + c.BIAS)
                require(y_force == y_control, "different predicted means")
            for x, y in zip(sorted(group)[:-1], sorted(group)[1:], strict=True):
                require(
                    abs(group[x] - group[y]) * height <= K * (y - x), "slope failure"
                )


def design(panels, fields, coefs):
    small, large = (panels[s] for s in c.BOTH)
    on, limits = envelope(large, fields, coefs)
    pin_design(small)
    require(
        all(large.rows[i] == row for i, row in small.rows.items()),
        "unmatched smaller design",
    )
    break_ties(large)
    rows = grid(large, on)
    for panel, count in ((small, 476), (large, 1982)):
        part = [r for r in rows if r[1] in panel.rows]
        verify_grid(panel, on, part)
        require(sum(r[3] for r in part) == count, "wrong responder count")
    return rows, limits


def stage(work, rows, limits, replay):
    name = "abundance_errors"
    template = (c.HERE / (name + ".plumb.in")).read_bytes()
    path = work / (name + ".plumb")
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        path.write_bytes(template)
    require(path.read_bytes() == template, "unreviewed abundance template")
    for stem, header, values in (
        ("stars", "id row lmc active cell metal logp colour", rows),
        ("layers", "id mapped wide active cap", limits),
    ):
        f = folder / (stem + ".csv")
        content = c.packed(header, values)
        if not replay:
            c.axis(
                folder,
                stem + "_axis",
                [r[0] for r in values],
                "abundance.design",
                "Dimensionless",
            )
            f.write_text(content)
        require(f.read_text() == content, "wrong abundance input")


def run(binary, root, r22, pp, work, replay):
    x, v, keep = c.system(r22)
    if not replay:
        c.stage_operator(work / "fit", x, v, keep)
    c.verify_projection(c.verify_run(work / "fit", binary, root, "projection", replay))
    hosts, dirs = c.directions(pp, root)
    panels = {s: c.catalogue(r22, s) for s in c.BOTH}
    full = panels[2662]
    require(tuple(hosts) == full.names[:-2], "host ordering")
    coefs = c.weights(full.names, full.rows, c.certified(x, v, dirs))
    rows, limits = design(panels, c.read_fields(pp), coefs)
    stage(work / "bounds", rows, limits, replay)
    results = c.verify_run(work / "bounds", binary, root, "abundance_errors", replay)
    require(len(results) == 9, "wrong number of native checks")
    for key, corr, lo, hi, K in CHECKS:
        print(
            key,
            "height between",
            need(hi, corr),
            "and",
            need(lo, corr),
            "mag at slope bound",
            K,
        )
    print("Both designs admit identical means at every star under the stated errors.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.work.resolve(),
        args.replay,
    )
