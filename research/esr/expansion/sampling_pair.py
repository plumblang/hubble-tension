"""Replay two continuous alternatives with identical compressed point predictions."""

import json
import tempfile
from pathlib import Path

import numpy as np
from scipy.integrate import quad

from age_shape import read
from audits import call, value, MODULES
from observations import HERE, K, options, unique, write
from render import SOURCE
from resolution import extra
from sampling import L, MID, H, P, R, U, V, selected, moments, basis

HALF = 0.004
MIX = 0.99


def pair(section, short):
    centers = np.array(
        [P, MID + HALF, H - HALF] if short else [L + HALF, MID - HALF, R]
    )
    m = np.linalg.solve(
        basis(centers, centers < MID, "point"), moments(section, "point")
    )
    if min(m) <= 0 or min(np.diff(centers)) <= 2 * HALF:
        raise ValueError("invalid ramp")
    return centers, m


def calculate(out):
    section = next(
        s for panel, label, s in selected(out) if (panel, label) == ("des", "p1_16")
    )
    row = next(r for r in read(out, "roots/des") if r["model"] == "p1_16")
    a, b = float(row["b1"]), float(row["b2"])

    def outside(x):
        return 1 / (1 + a * (x**3 - 1) + b * np.log(x))

    rows = []
    for tag in ("short", "long"):
        centers, m = pair(section, tag == "short")
        points = sorted([q for x in centers for q in (x - HALF, x + HALF)])

        def density(x):
            flat = section.right + m @ np.clip(
                (centers + HALF - x) / (2 * HALF), 0.0, 1.0
            )
            return (1 - MIX) * outside(x) + MIX * flat

        def elapsed(x, y):
            return (
                quad(lambda t: density(t) / t, x, y, points=points, epsrel=1e-12)[0]
                * section.scale
            )

        area = quad(density, L, H, points=points, epsrel=1e-12)[0]
        score = max(
            abs(area - section.radial),
            *[abs(density(x) - outside(x)) for x in (L, MID, H)],
        )
        if score > 1e-13:
            raise ValueError("operators changed")
        # The end of each downward ramp provides a one-sided slope witness.
        right = centers + HALF
        deriv = a * 3 * right**2 + b / right
        slopes = (
            right
            * ((1 - MIX) * deriv * outside(right) ** 2 + MIX * m / (2 * HALF))
            / np.array([density(x) for x in right])
        )
        dt = elapsed(U, V)
        rows.append(
            [
                tag,
                elapsed(P, R),
                dt,
                K * 1000 * (V - U) / (MID * dt),
                max(slopes),
                score,
                *m,
            ]
        )
    return rows


def run(args):
    root = args.scratch.resolve()
    root.mkdir(exist_ok=True, parents=True)
    modules = {k: (SOURCE / k).read_bytes() for k in MODULES}
    modules["pair.plumb"] = (HERE / "interpolation" / "pair.plumb").read_bytes()
    binary = args.binary.resolve()
    if not args.replay:
        if any(root.iterdir()):
            raise ValueError("use an empty directory")
        for k, v in modules.items():
            (root / k).write_bytes(v)
        call(root, binary, "lock", ".")
        call(
            root,
            binary,
            "check",
            "pair.plumb",
            "--offline",
            "--locked",
            "--out",
            "proof",
        )
    if any((root / k).read_bytes() != v for k, v in modules.items()):
        raise ValueError("changed module")
    receipt = root / "proof" / "receipt.json"
    call(root, binary, "lock", "--check", ".")
    call(root, binary, "replay", receipt, "--target", "pair.plumb", "--offline")
    doc = json.loads(receipt.read_bytes(), object_pairs_hook=unique)
    outcomes = doc["body"]["findings"]
    pending = {g["id"].rsplit(":", 1)[1] for g in doc["body"]["open_goals"]}
    if pending != {"regime.stellar_clock", "regime.template_near_fiducial"}:
        raise ValueError("unexpected transfer assumptions")
    for item in (
        "shared_area",
        "positive_masses",
        "same_operators",
        "kernel",
        "separated",
    ):
        if (
            outcomes.pop(item)["disposition"]["outcome"]["outcome"]
            != "conditional_result"
        ):
            raise ValueError("proof failed", item)
    rows = calculate(args.out)
    baseline = next(
        r for r in read(args.out, "monotone_audits") if r["model"] == "p1_16"
    )
    for name, col in (
        ("clocks", "clock_chi2"),
        ("sn", "shape_chi2"),
        ("geometry", "geometry_chi2"),
    ):
        measures = []
        for row in rows:
            finding = outcomes.pop(name + "_" + row[0])
            if finding["disposition"]["outcome"]["outcome"] != "compared":
                raise ValueError("expected conditional comparison")
            measures.append(finding["measures"])
            chi = value(measures[-1])
            if abs(chi - float(baseline[col])) > 1e-5:
                raise ValueError("changed score")
            row.append(chi)
        if measures[0] != measures[1]:
            raise ValueError("unequal Plumb score enclosures", name)
    if outcomes:
        raise ValueError("extra findings")
    for row in rows:
        row.append(doc["envelope"]["body_sha256"])
    with tempfile.TemporaryDirectory() as tmp:
        dest = args.out / "sampling_pair.csv"
        target = Path(tmp) / dest.name if args.replay else dest
        write(
            target,
            "model target_Myr window_Myr finite_H slope_witness max_error drop1 drop2 drop3 clocks sn bao body_sha256",
            rows,
        )
        if target.read_bytes() != dest.read_bytes():
            raise ValueError("changed pair results")
    print("two monotone witnesses", rows[1][1] - rows[0][1], "Myr apart")


if __name__ == "__main__":
    run(options(extra))
