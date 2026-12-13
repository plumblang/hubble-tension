"""Balance the 515 stars after an independent pair of abundance contrasts."""

import argparse
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import affine
import coincidence as c
import sharp_weights as sw
from geometric import quantile

require = c.require
HEADER = "id row host sign period colour metal left right"
END = F(1, 25)
CAP = F(1, 20)
DELTA = F(".015")
GAMMA = F(".2")
LIMIT = F(".001")


def endpoints(panel):
    stars, a, b, low = sw.system(panel)
    weights = []
    denominators = []
    for sign, lower, upper in (
        (-1, F(".18886632"), F(".18886633")),
        (1, F(".27207927"), F(".27207928")),
    ):
        b[-1] = sign * END * sw.UNIT
        x, _ = sw.recover(a, b, low, *sw.proposal(a, b, low, CAP), CAP)
        require(lower**2 < x @ x < upper**2, "wrong weight norm")
        den = math.lcm(*(q.denominator for q in x))
        denominators.append(den)
        weights.append([int(q * den) for q in x])
    rows = []
    for (i, g, p, k, z), left, right in zip(stars, *weights, strict=True):
        rows.append([f"r{i}", i, g + 1, 1 if g < 9 else -1, p, k, z, left, right])
    return rows, tuple(denominators)


def mixture(left, right):
    """Fraction of the positive endpoint, based only on independent spectroscopy."""
    require(left < 0 < right, "abundance contrasts do not bracket zero")
    return -F(left) / (F(right) - F(left))


def apply(rows, dens, fraction):
    require(0 <= fraction <= 1, "weights must be interpolated")
    lo, hi = dens
    return [
        s * ((1 - fraction) * F(left, lo) + fraction * F(right, hi))
        for _, _, _, s, _, _, _, left, right in rows
    ]


def check_scales():
    # Bound the probability of either input error exceeding LIMIT in magnitude.
    zspec = quantile(F("3.48075640"), F("3.48075641"), F(".99975"))
    zsize = quantile(F("2.65206980"), F("2.65206981"), F(".996"))
    zpower = quantile(F("1.28727056"), F("1.28727057"), F(".901"))
    require(
        zspec[1] * F(".27207928") * F(".0010559") < LIMIT, "spectral error too wide"
    )
    z = zsize[1] + zpower[1]
    require(z < F("3.93934039") and LIMIT + 2 * DELTA < END, "sign or quantile bound")
    require(
        affine.scales() == (c.HERE / "affine.csv").read_text(), "changed signal inputs"
    )
    q, value, lower, upper, _ = affine.a.CHECKS[1]
    require(q == "q00" and value == F(".0146"), "wrong reference")
    g = c.LOW * value / upper - 4 * c.BIAS - 2 * GAMMA * LIMIT
    require(
        2 * z * F(".00007613") < g and z * F(".27207928") * F(".00055962") < g,
        "insufficient photometric precision",
    )
    require(
        c.LOW * value / lower < 4 * c.BIAS + 2 * GAMMA * F(".0025"), "missing alias"
    )


def stage(work, rows, dens, replay):
    name = "spectroscopy.plumb"
    template = (c.HERE / (name + ".in")).read_bytes()
    data = work / "data"
    content = c.packed(HEADER, rows)
    require(
        content == (c.HERE / "spectral_weights.csv").read_text(),
        "changed endpoint weights",
    )
    for key, den in zip(("left", "right"), dens, strict=True):
        require(f"def {key}_den = {den}\n".encode() in template, "wrong denominator")
    if not replay:
        data.mkdir(parents=True)
        (work / name).write_bytes(template)
        c.axis(
            data,
            "stars_axis",
            [r[0] for r in rows],
            "spectroscopy.design",
            "Dimensionless",
        )
        (data / "stars.csv").write_text(content)
    require((work / name).read_bytes() == template, "unreviewed spectroscopy module")
    require((data / "stars.csv").read_text() == content, "different spectral design")


def run(binary, root, r22, pp, work, replay):
    affine.run(binary, root, r22, pp, work / "response", replay)
    rows, dens = endpoints(c.catalogue(r22, 2662))
    check_scales()
    stage(work / "measurement", rows, dens, replay)
    findings = c.verify_run(work / "measurement", binary, root, "spectroscopy", replay)
    require(len(findings) == 12, "unexpected native check count")
    print(
        "Verified two 515-star contrasts and the conditional spectroscopy requirements."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    exe = shutil.which(args.plumb)
    if not exe:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(exe).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.work.resolve(),
        args.replay,
    )
