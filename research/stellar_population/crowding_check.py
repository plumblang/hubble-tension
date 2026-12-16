"""Replay the background-only rival and its limits on the historical R22 design."""

import argparse
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import ndtr, ndtri

from crowding_dual import GRID, RADIUS, certify
from crowding_models import BITS, SRC, slopes, sources, witnesses
from crowding_rows import build, inj, packed, require
from geometric import normal, quantile
from influence import FLOOR
from panel_check import Run, output
from panel_information import bounds
from panel_rows import STEP

LOCK = "1fdcb9af20b5c1c9db35cfb40c69cf357b1129f62a5d4d9ee3f26eaf535d762f"
TARGET = F(".048")
FIT = {
    "baseline": (3093, "3243.6552", "3243.6554"),
    "stellar_history": (3093, "3242.4329", "3242.4330"),
    "free_history": (3055, "3216.1851", "3216.1853"),
    "field_rival": (3093, ".03408223", ".03408224"),
    "free_force": (3055, ".0294499618", ".0294499619"),
    "free_tracks": (3055, ".1725428", ".1725429"),
    "free_wide": (3055, ".2782940", ".2782942"),
}
CHECKS = {
    "residuals": {
        "grid",
        "baseline",
        "stellar_history",
        "free_history",
        "field_rival",
        "free_force",
    },
    "diagnostic": {
        "second_grid",
        "third_grid",
        "witnesses",
        "normalize_populations",
        "residual_score",
        "reference_score",
        "free_tracks",
        "free_wide",
        "no_precision",
        "hosts_1_to_10",
        "hosts_11_to_20",
        "hosts_21_to_30",
        "hosts_31_to_37",
        "all_mixtures",
        "tracks_at_larger_budget",
        "wide_always_powered",
        "fixed_boundary",
        "old_normalization",
        "written_coefficient",
    },
}


def findings(name, items):
    require(set(items) == CHECKS[name], "wrong findings")
    fits = {}
    for key, item in items.items():
        disposition = item["disposition"]
        if key == "no_precision":
            require(
                disposition["disposition"] == "blocked"
                and disposition["reason"] == "domain_violation",
                "missing refusal",
            )
            continue
        result = disposition["outcome"]
        if key == "wide_always_powered":
            require(
                result["outcome"] == "conflict" and result["kind"] == "exact_witness",
                "missing conflict",
            )
        elif key in FIT:
            m = item["measures"]
            dof, lo, hi = FIT[key]
            a, b = bounds(m["chi2_min"])
            require(
                result["outcome"] == "compared"
                and int(m["dof"]) == dof
                and F(m["spd.m"]) >= FLOOR
                and F(lo) < a <= b < F(hi),
                f"unverified fit {key}",
            )
            fits[key] = m
        else:
            require(result["outcome"] == "conditional_result", f"wrong result {key}")
    return fits


def certified_scores(d, signals, duals):
    t, z, test, _ = duals
    for dual, lo, hi in (
        (z, ".010810511", ".010810512"),
        (test, ".010873747", ".010873748"),
    ):
        require(
            (F(lo) + dual.radius) ** 2 < dual.variance < (F(hi) - dual.radius) ** 2,
            "uncertified score scale",
        )
    require(max(abs(d.y)) < 30 and max(abs(d.signal)) < 1, "score error multiplier")
    observed = -sum(int(n) * F(y) for n, y in zip(z.grid(), d.y, strict=True)) / GRID
    require(
        abs(observed + F(".008667796678")) + 30 * RADIUS < F("1e-11"),
        "historical response",
    )
    # The historical scalar and score are enclosed independently by
    # old_normalization and reference_score on the rounded weight grid.
    ratio = (TARGET + 2 * RADIUS) / (TARGET - 2 * RADIUS)
    require(
        F(FIT["free_force"][1]) / ratio**2 > F(".02944996")
        and F(FIT["free_force"][2]) * ratio**2 < F(".02944997")
        and ratio - 1 + RADIUS + F("1e-12") < F("1e-10"),
        "reference normalization",
    )
    for s, key in zip(signals[1::2], ("free_tracks", "free_wide"), strict=True):
        c = F(int(t.grid() @ s), GRID << BITS)
        require(abs(c - TARGET) + RADIUS < F("2e-13"), "renormalization error")
        factor = TARGET / (c - RADIUS)
        require(
            factor * F(".15174") < F(".1517446"), "renormalization exceeds gain cap"
        )
        require(
            factor**2 * F(FIT[key][2])
            < F(".172543" if key == "free_tracks" else ".278295"),
            "scaled residual",
        )
        projection = F(int(z.grid() @ s), GRID << BITS)
        require(
            0 < projection < TARGET
            and max(abs(factor - 1), abs(TARGET / (c + RADIUS) - 1)) * projection
            + factor * RADIUS
            < F("1e-10"),
            "scaled projection",
        )
    require(
        (1 + F(".068438")) * RADIUS * F("5.17") * F(".151744601") < F("1e-11"),
        "support allowance",
    )
    critical = quantile(F("2.57582930"), F("2.57582931"), F(".995"))
    power = quantile(F("1.28155156"), F("1.28155157"), F(".90"))
    require(
        tuple(x + y for x, y in zip(critical, power, strict=True))
        == (F("3.85738086"), F("3.85738088")),
        "Gaussian threshold",
    )
    # Monotonicity of the normal integral turns these bounds on D into power bounds.
    for key, proj, small, big, lower, upper in (
        ("free_force", ".000453756943", "4.40149", "4.40150", ".96604", ".96606"),
        ("free_wide", ".007504180024", "3.78292", "3.78294", ".88629", ".88632"),
    ):
        low, high = map(F, FIT[key][1:])
        gap = TARGET - F(proj)
        require(
            F(small) ** 2
            < low - F("1e-10") + ((gap - F("1e-10")) / F(".010810512")) ** 2
            and high + F("1e-10") + ((gap + F("1e-10")) / F(".010810511")) ** 2
            < F(big) ** 2,
            "distance bracket",
        )
        require(
            normal(F(small) - critical[1])[0] > F(lower)
            and normal(F(big) - critical[0])[1] < F(upper),
            "power bracket",
        )
    field = F(".03408224")
    require(
        F(".184615") ** 2 > field
        and 1 - normal(critical[0] - F(".184615"))[0] < F(".008397"),
        "constant-offset power",
    )


def refit(d, signals, duals, fits):
    t, z, robust, a = duals
    t, z, robust = [q.grid().astype(float) / GRID for q in (t, z, robust)]
    a = np.array(a, float)
    primary = inj.WhitenedFit(d.x, d.v)
    extra = inj.WhitenedFit(np.column_stack((d.x, d.u)), d.v)
    step = np.zeros_like(d.y)
    step[:2150] = float(STEP) * d.active[d.groups[:2150]]
    historical_gap = float(TARGET) - t @ step
    require(1.8e-13 < historical_gap < 1.84e-13, "historical coefficient")
    step *= float(TARGET) / (t @ step)
    np.testing.assert_allclose(primary.residual(step), 0, atol=1e-12)
    np.testing.assert_allclose(
        [t @ step, t @ d.signal], float(TARGET), rtol=0, atol=1e-14
    )
    np.testing.assert_allclose(np.array([z, robust]) @ d.x, 0, atol=1e-14)
    np.testing.assert_allclose(t @ d.u, a, atol=1e-14, rtol=0)
    for q in z, robust:
        np.testing.assert_allclose(q @ d.u, a, atol=1e-14, rtol=0)
    track, broad = signals[1::2] / (1 << BITS)
    for k, f, y in (
        ("baseline", primary, d.y),
        ("stellar_history", primary, d.y + d.signal),
        ("field_rival", primary, d.signal),
        ("free_force", extra, d.signal),
        ("free_history", extra, d.y),
        ("free_tracks", extra, track),
        ("free_wide", extra, broad),
    ):
        m = fits[k]
        lo, hi = map(float, bounds(m["chi2_min"]))
        r = f.residual(y)
        require(lo <= r @ r <= hi, f"QR score {k}")
        beta = f.coefficients(y)
        require(
            {name[5:] for name in m if name.startswith("qhat.")}
            == set(d.columns[: len(beta)]),
            "coefficient axes",
        )
        for label, b in zip(d.columns, beta):
            left, right = map(float, bounds(m["qhat." + label]))
            require(left - 1e-12 <= b <= right + 1e-12, f"QR coefficient {k}.{label}")
    h = solve_triangular(extra.upper.T, np.r_[np.zeros(45), a], lower=True)
    sigma = np.linalg.norm(h)
    np.testing.assert_allclose(
        solve_triangular(extra.lower.T, extra.basis @ h), z, atol=1e-14, rtol=0
    )
    normal_step = solve_triangular(extra.upper, h)[45:] / sigma**2
    fits_at_target = []
    for label, vector in (
        ("historical", -d.y),
        ("central", d.signal),
        ("tracks", track),
        ("broad", broad),
    ):
        y = vector if label == "historical" else vector * (float(TARGET) / (t @ vector))
        theta = extra.coefficients(y)[45:] + normal_step * (float(TARGET) - z @ y)
        fits_at_target.append(theta)
        np.testing.assert_allclose(t @ (d.u @ theta), float(TARGET), atol=1e-13, rtol=0)
        r = primary.residual(y - d.u @ theta)
        free = extra.residual(y)
        expected = free @ free + ((float(TARGET) - z @ y) / sigma) ** 2
        np.testing.assert_allclose(r @ r, expected, atol=2e-10, rtol=0)
        print(
            f"{label}: projected {z @ y * 1000:+.6f} mmag, constrained residual squared {expected:.8f}"
        )
    profiles = []
    for mmag in (0, 1.371, 1.377, 3, 5.887, 5.888, 6, 10, 20, 30, 40, 48):
        gap = max(0, float(TARGET) - mmag / 1000 - z @ d.signal)
        dist = np.sqrt(
            np.linalg.norm(extra.residual(d.signal)) ** 2 + (gap / sigma) ** 2
        )
        profiles.append((mmag, f"{dist:.7f}", f"{ndtr(dist - ndtri(0.995)):.8f}"))
    hosts = packed(
        "host count loading historical fixed tracks broad",
        (
            (
                h,
                int(np.sum(d.groups == j)),
                f"{a[j]:.10f}",
                *(f"{x[j]:.8f}" for x in fits_at_target),
            )
            for j, h in enumerate(d.hosts)
        ),
    )
    return {
        "coefficients.csv": hosts,
        "power.csv": packed("hidden_mmag distance power", profiles),
    }


def run(binary, r22, pp, std, work, replay):
    require(__debug__, "enable Python input checks")
    experiment = Run(binary, std, work, replay, lock=LOCK)
    if not replay:
        (experiment.source / "data").mkdir(parents=True)
    lock = inj.checked(SRC / "reviewed.lock", LOCK)
    output(experiment.source / "plumb.lock", lock.read_bytes(), replay)
    d = build(r22)
    signals = witnesses(d)
    print("Verified 2,593 loadings and 3,360,528 off-diagonal pairs.")
    duals = certify(d, pp, signals[1] / (1 << BITS))
    grids = [q.grid() for q in duals[:3]]
    for path, content in sources(d, r22, pp, signals, grids, slopes(r22)):
        output(experiment.source / path, content, replay)
    experiment.execute("lock", "--check", ".")
    experiment.execute("validate", ".", local_std=False)
    fits = {}
    for name in CHECKS:
        fits.update(findings(name, experiment.check(name)))
    certified_scores(d, signals, duals)
    for path, content in refit(d, signals, duals, fits).items():
        output(work / path, content.encode(), replay)
    print(
        "Historical profiles and conditional power bounds verified. No independent outcomes supplied."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("r22", "pp", "work"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--plumb", type=Path, required=True)
    parser.add_argument("--std", type=Path, required=True)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    run(
        args.plumb.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.std.resolve(),
        args.work.resolve(),
        args.replay,
    )
