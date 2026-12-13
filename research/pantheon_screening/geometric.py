"""A signed distance comparison that covers every monotone screening law."""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import itertools
from math import lcm
from pathlib import Path
import shutil

from colour import dot, normal, packed
from quartet import FLOOR, POSSIBLE
from targets import (
    ANCHORS,
    CONTROL,
    DEFAULT_SOURCE,
    HERE,
    MAXIMUM,
    axis,
    execute,
    interval,
    outward,
    read_fields,
    receipt,
    reductions,
    responders,
    use_data,
    weight,
)

PANEL = (
    "N0691",
    "N1015",
    "N2608",
    "N3583",
    "N5643",
    "N7250",
    "N7541",
    "N7678",
    "U9391",
)
WIDTH = F(10673, 10334)
TIGHT = (
    "000001000",
    "000101000",
    "000111000",
    "010101011",
    "010111100",
    "010111111",
    "111111111",
)
ROUNDED = (
    32316272144,
    135520801690,
    32316272144,
    150116153513,
    84119965070,
    189317843895,
    72931313260,
    102434266722,
    102434266722,
)
SCALE = 10**12


@dataclass(frozen=True)
class Pattern:
    label: str
    members: frozenset
    field: str
    order: str
    mass: F

    @property
    def bits(self):
        return tuple(map(int, self.label))


def singletons(fields, hosts, width):
    result = set()
    for f in fields.values():
        edges = {h: interval(f[h], width) for h in hosts | set(ANCHORS)}
        for h in hosts:
            if edges[h][0] < min(v[1] for g, v in edges.items() if h != g):
                result.add(h)
    return result


def support(fields, cases, width=WIDTH):
    if set(cases) != {"positional", "q00", "q01", "q10", "q11"}:
        raise ValueError("unrecognized geometric design")
    return layer_support(fields, cases, width)


def layer_support(fields, cases, width=WIDTH):
    hosts = set(next(iter(cases.values())))
    if not set(PANEL) <= hosts or len(hosts) != 37 or len(fields) != 15:
        raise ValueError("unrecognized geometric hosts or fields")
    den = lcm(*(x.denominator for w in cases.values() for x in w.values()))
    units = {tag: {h: int(x * den) for h, x in w.items()} for tag, w in cases.items()}
    for w in units.values():
        if set(w) != hosts or sum(w.values()) != den or min(w.values()) <= 0:
            raise ValueError("invalid calibration weights")
    best = {}
    for rule, f in fields.items():
        edges = {h: interval(f[h], width) for h in hosts | set(ANCHORS)}
        if responders(f, hosts, width=width) & CONTROL:
            raise ValueError("controls are no longer screened")
        for subset in itertools.product((0, 1), repeat=len(PANEL)):
            off = {h for h, v in zip(PANEL, subset, strict=True) if not v}
            # To maximize weight, place anchors and required zeros high, all others low.
            cap = min(edges[a][1] for a in off | set(ANCHORS))
            active = frozenset(h for h in hosts - off if edges[h][0] < cap)
            if set(PANEL) - off - active:
                continue
            if len(off) == len(PANEL):
                if active:
                    raise ValueError("unseen positive layer")
                continue
            label = "".join(map(str, subset))
            for tag, w in units.items():
                mass = sum(w[h] for h in active)
                if label not in best or mass > best[label][0]:
                    best[label] = mass, active, rule, tag
    return {
        k: Pattern(k, members, field, tag, F(m, den))
        for k, (m, members, field, tag) in sorted(best.items())
    }


def solve(matrix, vector):
    # The seven binary rows are independent. Eliminate on exact rationals.
    a = [[*map(F, row), v] for row, v in zip(matrix, vector, strict=True)]
    for i, row in enumerate(a):
        if row[i] <= 0:
            raise ValueError("dependent active patterns")
        row[:] = [v / row[i] for v in row]
        for j, r in enumerate(a):
            if i != j:
                r[:] = [v - r[i] * x for v, x in zip(r, row, strict=True)]
    return [r[-1] for r in a]


def optimize(family):
    if len(family) != 352:
        raise ValueError("incomplete set of monotone layers")
    active = [family[s] for s in TIGHT]
    if any(p.order != "positional" or p.mass * MAXIMUM[0] <= POSSIBLE for p in active):
        raise ValueError("dual witnesses not attainable at the common primary point")
    rows = [p.bits for p in active]
    # (I+11'/2)^-1 = I-11'/11 for the nine coefficients.
    projected = [[v - F(sum(row), 11) for v in row] for row in rows]
    gram = [[dot(r, p) for p in projected] for r in rows]
    dual = solve(gram, [p.mass for p in active])
    t = [dot(dual, col) for col in zip(*projected, strict=True)]
    if min(dual) <= 0 or min(t) <= 0:
        raise ValueError("negative weight or multiplier")
    if any(dot(p.bits, t) < p.mass for p in family.values()):
        raise ValueError("an allowed pattern falls outside the bound")
    if any(dot(p.bits, t) != p.mass for p in active):
        raise ValueError("invalid active constraints")
    if any(
        dot(dual, col) != val + sum(t) / 2
        for val, col in zip(t, zip(*rows, strict=True), strict=True)
    ):
        raise ValueError("invalid stationarity")
    if tuple(-(-val * SCALE // 1) for val in t) != ROUNDED:
        raise ValueError("review the rounded coefficients")
    return t, dual


def quantile(lo, hi, prob):
    if not normal(lo)[1] < prob < normal(hi)[0]:
        raise ValueError("invalid normal bracket")
    return lo, hi


def power(t):
    x = quantile(F("2.57582930"), F("2.57582931"), F(".995"))
    y = quantile(F("1.28155156"), F("1.28155157"), F(".9"))
    zl, zh = x[0] + y[0], x[1] + y[1]
    measured = [F(v, SCALE) for v in ROUNDED]
    for coeff in t, measured:
        total = sum(coeff)
        norm2 = dot(coeff, coeff) + total**2 / 2
        if not (F(".04736512") < FLOOR / total < F(".04736513")):
            raise ValueError("unexpected minimum signed signal")
        for bias, diag, full in [
            ("0", ".01537206", ".00613954"),
            (".003", ".01147753", ".00458408"),
        ]:
            gap = FLOOR - 4 * total * F(bias)
            for lim, var in [(F(diag), norm2), (F(full), 4 * total**2)]:
                if not (
                    gap > 0
                    and (zh * lim) ** 2 * var
                    < gap**2
                    < (zl * (lim + F("1e-8"))) ** 2 * var
                ):
                    raise ValueError("wrong precision bracket")


def wider_example(fields, weights):
    f = fields["curvature_1_4"]
    h = "N5861"
    if interval(f[h], WIDTH)[0] != interval(f["N7250"], WIDTH)[1]:
        raise ValueError("field crossing moved")
    width = F("1.033")
    edges = {k: interval(f[k], width) for k in set(weights) | set(ANCHORS)}
    split = min(v[1] for g, v in edges.items() if g != h)
    cap = min(edges[g][1] for g in ANCHORS)
    if not edges[h][0] < split < cap:
        raise ValueError("singleton response unavailable")
    # Keep N5861 alone below split. Place every other host with lower
    # edge below cap at max(split, lower edge) and all anchors high.
    active = responders(f, set(weights), width=width)
    first, rest = weights[h], weight(weights, active - {h})
    step = (POSSIBLE - F(".6") * first) / rest
    t = sum(x for x, g in zip(ROUNDED, PANEL, strict=True) if g in active)
    signal = t * step / sum(ROUNDED)
    if (
        active & CONTROL
        or not 0 < step < F(".6") < MAXIMUM[0]
        or not F(".04627951") < signal < F(".04627952")
    ):
        raise ValueError("width example no longer falsifies the proposed bound")
    return first, rest, t


def tables(directory, root):
    fields = read_fields(directory)
    cases, _, _ = reductions(directory, root)
    weights = cases["positional"]
    hosts = set(weights)
    for width in F(1), WIDTH:
        if singletons(fields, hosts, width) != set(PANEL):
            raise ValueError("wrong minimal support")
    family = support(fields, cases)
    t, dual = optimize(family)
    power(t)
    first, rest, signal = wider_example(fields, weights)
    rows = []
    for p in family.values():
        upper = outward(p.mass)[1]
        if F(upper) > F(dot(p.bits, ROUNDED), SCALE):
            raise ValueError("outward rounding lost the guarantee")
        rows.append(["m" + p.label + "_" + p.field + "_" + p.order, *p.bits, upper])
    print(
        "minimum mean",
        float(FLOOR / sum(t)),
        "total",
        float(sum(t)),
        "design norm",
        float(dot(t, t) + sum(t) ** 2 / 2) ** 0.5,
        "smallest multiplier",
        float(min(dual)),
    )
    return dict(
        patterns=packed("id a b c d e f g h i weight_hi", rows),
        stress=packed(
            "id first_lo first_hi rest_lo rest_hi selected",
            [["curvature_1_4", *outward(first), *outward(rest), signal]],
        ),
    )


def stage(work, data, replay=False):
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
    for name, value in data.items():
        labels = [s.split(",", 1)[0] for s in value.splitlines()[1:]]
        path = folder / (name + ".csv")
        if not replay:
            axis(folder, name, labels, "design." + name, "Dimensionless")
            path.write_text(value)
        if path.read_text() != value:
            raise ValueError("unreviewed design table")
    template = HERE / "geometric.plumb.in"
    path = work / "geometric.plumb"
    if not replay:
        shutil.copyfile(template, path)
    if path.read_bytes() != template.read_bytes():
        raise ValueError("unreviewed equations")


def run(binary, root, directory, work, replay):
    use_data(root)
    data = tables(directory, root)
    if data["patterns"] != (HERE / "geometric.csv").read_text():
        raise ValueError("the reviewed patterns changed")
    stage(work, data, replay)
    reviewed = HERE / "geometric.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed geometric design lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/geometric", "--target", "geometric.plumb")
    else:
        execute(
            binary,
            work,
            "check",
            "--locked",
            "geometric.plumb",
            "--out",
            "runs/geometric",
        )
    findings = receipt(work, "geometric")
    if len(findings) != 9:
        raise ValueError("missing geometric checks")
    print("All", len(findings), "geometric design expectations passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
