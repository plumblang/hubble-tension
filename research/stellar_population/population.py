"""Population-transfer stress test using only pinned development inputs."""

import argparse
import csv
from decimal import Decimal as D
import hashlib
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.linalg import cho_factor, cho_solve, cholesky, qr, solve_triangular

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parent / "pantheon_screening"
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
CONTROL = ("N4424", "N4639")
ANCHORS = ("MW", "LMC", "N4258")
T = (
    np.array(
        (
            32316272144,
            135520801690,
            32316272144,
            150116153513,
            84119965070,
            189317843895,
            72931313260,
            102434266722,
            102434266722,
        ),
        dtype=float,
    )
    / 10**12
)
U = T.sum()
WIDTH = D(10673) / D(10334)
SECOND = (421, 452, 445, 434, 418, 400, 381, 367, 358)
THIRD = (367, 361, 379, 358, 346, 348, 358, 392, 395)
R22_HASH = {
    "ally_shoes_ceph_topantheonwt6.0_112221.fits": "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433",
    "alll_shoes_ceph_topantheonwt6.0_112221.fits": "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8",
    "allc_shoes_ceph_topantheonwt6.0_112221.fits": "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172",
    "table2.tex": "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4",
    "Table_I.txt": "4d19cff6055352f51e7ecceefc35bc00e0d6cfe90ccbdeabe7205913d88ae2df",
}
PP_HASH = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
}


def checked(path, expected):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != expected:
        raise ValueError(f"wrong release bytes: {path}")
    return path


def population(r22):
    for name, sha in R22_HASH.items():
        checked(r22 / name, sha)
    design = fits.getdata(r22 / "alll_shoes_ceph_topantheonwt6.0_112221.fits")[
        :46, :3215
    ].T.astype(float)
    rows = [
        (part[0].strip(), D(part[4].strip()))
        for line in (r22 / "table2.tex").read_text().splitlines()[8:2158]
        if len(part := line.split("&")) > 4
    ]
    names = np.array([h for h, _ in rows])
    hosts = sorted(set(names))
    assert len(rows) == 2150 and len(hosts) == 37
    np.testing.assert_array_equal(design[:2150, :37], names[:, None] == hosts)
    np.testing.assert_array_equal(design[:2150, 38], 1)
    np.testing.assert_array_equal(
        design[:, :37].sum(axis=1) - design[:, 42], np.arange(3215) < 2150
    )
    p = design[:2150, 41]
    rounded = p.astype(np.float32)
    np.testing.assert_array_equal(rounded, p)
    lower, upper = [
        10 ** (1 + (p + np.nextafter(rounded, np.float32(end))) / 2)
        for end in (-np.inf, np.inf)
    ]
    for i, (_, printed) in enumerate(rows):
        tolerance = float(D(10) ** printed.as_tuple().exponent) / 2
        assert lower[i] <= float(printed) + tolerance
        assert upper[i] >= float(printed) - tolerance
    mass = 10 ** (0.7705 + 0.2754 * p)
    grid = np.arange(5, 14)
    second = np.interp(mass, grid, np.array(SECOND) / 100)
    third = np.interp(mass, grid, np.array(THIRD) / 100)
    assert 5 <= mass.min() and mass.max() <= 13
    return names, mass, 0.65 + second, 0.65 + third


def positional(pp):
    for name, sha in PP_HASH.items():
        checked(pp / name, sha)
    checked(
        SCREEN / "hosts.csv",
        "7f13e307a77262c32bd9fcbb8792f227e706cce15e75763d8cdea498f363bb00",
    )
    lines = (pp / "Pantheon+SH0ES.dat").read_text().splitlines()
    headings = lines[0].split()
    assert len(set(headings)) == len(headings)
    data = [
        dict(zip(headings, line.split(), strict=True))
        for line in lines[1:]
        if line.strip()
    ]
    indices = np.array([i for i, row in enumerate(data) if row["IS_CALIBRATOR"] == "1"])
    assert len(data) == 1701 and len(indices) == 77
    mapping = {}
    for event in csv.DictReader((SCREEN / "hosts.csv").read_text().splitlines()):
        name = {"N0105": "N105A", "N0976": "N976A"}.get(event["host"], event["host"])
        mapping[event["event"]] = (name, D(event["mu_no_sn"]))
    assert len(mapping) == 42
    names = []
    for i in indices:
        row = data[i]
        event = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}.get(
            row["CID"], row["CID"]
        )
        name, mu = mapping[event]
        assert abs(D(row["CEPH_DIST"]) - mu) <= D("0.002")
        names.append(name)
    raw = np.fromfile(pp / "Pantheon+SH0ES_STAT+SYS.cov", sep=" ")
    assert raw.size == 1 + 1701**2 and raw[0] == 1701
    sub = raw[1:].reshape(1701, 1701)[np.ix_(indices, indices)]
    sub = (sub + sub.T) / 2
    v_inv_1 = cho_solve(cho_factor(sub), np.ones(77))
    w = v_inv_1 / v_inv_1.sum()
    out = {h: w[np.array(names) == h].sum() for h in sorted(set(names))}
    assert (
        len(out) == 37 and min(out.values()) > 0 and abs(sum(out.values()) - 1) < 1e-12
    )
    return out


def field_boxes(r22):
    lines = (r22 / "Table_I.txt").read_text().splitlines()[21:]
    boxes = {}
    for line in lines:
        h, *v, radius = line.split()
        if radius == "0.4":
            lo, mid, hi = map(D, v[:3])
            boxes[h] = (mid - WIDTH * (mid - lo), mid + WIDTH * (hi - mid))
    return boxes


def r22_operator(r22):
    x = fits.getdata(r22 / "alll_shoes_ceph_topantheonwt6.0_112221.fits")[
        :46, :3215
    ].T.astype(float)
    v = fits.getdata(r22 / "allc_shoes_ceph_topantheonwt6.0_112221.fits")[
        :3215, :3215
    ].astype(float)
    assert np.array_equal(v, v.T)

    def operator(rows, columns):
        xx = x[np.ix_(rows, columns)]
        vv = v[np.ix_(rows, rows)]
        factor = cho_factor(vv, lower=True, check_finite=False)
        inv_x = cho_solve(factor, xx, check_finite=False)
        normal_factor = cho_factor(xx.T @ inv_x, lower=True, check_finite=False)
        map_to_q = cho_solve(normal_factor, inv_x.T, check_finite=False)

        def fit(s):
            return map_to_q @ s[rows]

        return fit, map_to_q

    all_fit, _ = operator(np.arange(3215), np.arange(46))
    non_sn_rows = np.flatnonzero(x[:, 42] == 0)
    assert len(non_sn_rows) == 3138
    cep_fit, cep_map = operator(
        non_sn_rows, np.array([i for i in range(46) if i != 42])
    )
    uniform = np.zeros(3215)
    uniform[:2150] = 1
    q = all_fit(uniform)
    expected = np.zeros(46)
    expected[:37] = 1
    expected[42] = -1
    np.testing.assert_allclose(q, expected, rtol=0, atol=3e-10)
    q = cep_fit(uniform)
    np.testing.assert_allclose(q[:37], 1, rtol=0, atol=3e-10)
    np.testing.assert_allclose(q[37:], 0, rtol=0, atol=3e-10)
    original = fits.getdata(r22 / "ally_shoes_ceph_topantheonwt6.0_112221.fits")[
        :3215
    ].astype(float)
    assert -19.2518075 < all_fit(original)[42] < -19.2518072
    return all_fit, cep_fit, cep_map, non_sn_rows


def crossing_optimum(names, active, b2, b3, l_kernel, c_kernel, by_host=False):
    choices = []
    for h in sorted(active):
        row = np.flatnonzero(names == h)
        if by_host:
            choices.append(row)
        else:
            choices.extend([np.array([i]) for i in row])
    base_l = sum(float(l_kernel[idx] @ b3[idx]) for idx in choices)
    base_c = sum(float(c_kernel[idx] @ b3[idx]) for idx in choices)
    deltas = np.array(
        [
            (
                float(l_kernel[idx] @ (b2[idx] - b3[idx])),
                float(c_kernel[idx] @ (b2[idx] - b3[idx])),
            )
            for idx in choices
        ]
    )
    if not base_c + np.minimum(deltas[:, 1], 0).sum() > 0:
        raise ValueError("some crossing assignment has a nonpositive calibration shift")

    def selected(r):
        use_second = deltas[:, 0] - r * deltas[:, 1] < 0
        num = base_l + deltas[use_second, 0].sum()
        den = base_c + deltas[use_second, 1].sum()
        return num, den, use_second

    lo, hi = 0.0, 2.0
    assert selected(lo)[0] > 0 and selected(hi)[0] - hi * selected(hi)[1] < 0
    for _ in range(80):
        mid = (lo + hi) / 2
        num, den, _ = selected(mid)
        if num - mid * den > 0:
            lo = mid
        else:
            hi = mid
    num, den, flags = selected(hi)
    assert den > 0 and abs(num / den - hi) < 1e-12
    return num, den, flags, choices


def qr_check(r22, injection, expected):
    x = fits.getdata(r22 / "alll_shoes_ceph_topantheonwt6.0_112221.fits")[
        :46, :3215
    ].T.astype(float)
    v = fits.getdata(r22 / "allc_shoes_ceph_topantheonwt6.0_112221.fits")[
        :3215, :3215
    ].astype(float)
    rows = np.flatnonzero(x[:, 42] == 0)
    columns = np.array([i for i in range(46) if i != 42])
    lower = cholesky(v[np.ix_(rows, rows)], lower=True, check_finite=False)
    design = solve_triangular(
        lower, x[np.ix_(rows, columns)], lower=True, check_finite=False
    )
    signal = solve_triangular(lower, injection[rows], lower=True, check_finite=False)
    basis, upper = qr(design, mode="economic", check_finite=False)
    q = solve_triangular(upper, basis.T @ signal, check_finite=False)
    np.testing.assert_allclose(q, expected, rtol=0, atol=2e-9)
    return float(np.max(np.abs(q - expected)))


def run(r22, pp):
    names, mass, b2, b3 = population(r22)
    weights = positional(pp)
    assert set(weights) == set(names)
    boxes = field_boxes(r22)
    assert set(weights) | set(ANCHORS) <= set(boxes)
    hosts = sorted(weights)
    cap = min(boxes[h][1] for h in ANCHORS)
    active = {h for h in hosts if boxes[h][0] < cap}
    assert (
        len(active) == 32 and set(PANEL) <= active and not active.intersection(CONTROL)
    )
    assert abs(sum(weights[h] for h in sorted(active)) - 0.9015071551551693) < 2e-13
    assert (names.size, int(np.isin(names, list(active)).sum())) == (2150, 1982)
    print(
        "stars",
        len(names),
        "responders",
        len(active),
        "mass range",
        mass.min(),
        mass.max(),
        "slope range",
        min(np.minimum(b2, b3)),
        max(np.maximum(b2, b3)),
    )
    k = {
        h: float(
            np.mean(
                (np.minimum(b2, b3) if h in PANEL else np.maximum(b2, b3))[names == h]
            )
        )
        for h in active
    }
    mean_cal = sum(weights[h] * k[h] for h in sorted(active))
    mean_l = sum(T[j] * k[h] for j, h in enumerate(PANEL)) / U
    print(
        "equal-star mean, target lower crossing, others higher:",
        "L",
        0.048 * mean_l / mean_cal,
        "x",
        10 ** (0.048 / mean_cal / 2.5) - 1,
    )
    all_fit, cep_fit, cep_map, non_sn_rows = r22_operator(r22)
    assert np.array_equal(non_sn_rows[:2150], np.arange(2150))
    print(
        "negative star-to-host GLS coefficients",
        int((cep_map[:37, :2150] < -1e-12).sum()),
    )
    step = np.zeros(3215)
    step[:2150] = np.isin(names, list(active))
    np.testing.assert_allclose(
        cep_fit(step)[:37],
        [float(h in active) for h in sorted(hosts)],
        rtol=0,
        atol=3e-10,
    )
    scale = {
        "uniform": np.full(len(names), 4.5),
        "all_second": b2,
        "all_third": b3,
        "target_low_other_high": np.where(
            np.isin(names, PANEL), np.minimum(b2, b3), np.maximum(b2, b3)
        ),
    }
    for label, b in scale.items():
        injected = np.zeros(3215)
        injected[:2150] = b * np.isin(names, list(active))
        q = all_fit(injected)
        c = cep_fit(injected)
        hcoef = dict(zip(sorted(hosts), c[:37], strict=True))
        cpos = sum(weights[h] * hcoef[h] for h in hosts)
        g = 0.048 / cpos
        x = 10 ** (g / 2.5) - 1
        contrast = g * (
            sum(T[j] * hcoef[h] for j, h in enumerate(PANEL)) / U
            - sum(hcoef[h] for h in CONTROL) / 2
        )
        print(
            "R22",
            label,
            "x",
            x,
            "L_Cep_only",
            contrast,
            "C_pos_if_transferred",
            g * cpos,
            "C_R22_joint",
            -g * q[42],
            "control",
            [g * hcoef[h] for h in CONTROL],
            "slope_Cep_only",
            g * c[40],
        )
    basis_l = np.zeros(37)
    basis_c = np.zeros(37)
    for j, h in enumerate(sorted(hosts)):
        basis_l[j] = (T[PANEL.index(h)] / U if h in PANEL else 0) - (
            0.5 if h in CONTROL else 0
        )
        basis_c[j] = weights[h]
    l_kernel = (basis_l @ cep_map[:37, :])[:2150]
    c_kernel = (basis_c @ cep_map[:37, :])[:2150]
    k = sum(abs(basis_l[j] - basis_c[j] / U) for j in range(37))
    k_screened = sum(
        abs(basis_l[j] - basis_c[j] / U)
        for j, h in enumerate(sorted(hosts))
        if h not in CONTROL
    )
    print(
        "host-mismatch L bound coefficient K",
        k,
        "if controls exactly zero",
        k_screened,
        "required max host error at C=0.048 to retain 0.04736512 floor",
        (0.048 / U - 0.04736512) / k,
    )
    for grouping in (True, False):
        num, den, flags, choices = crossing_optimum(
            names, active, b2, b3, l_kernel, c_kernel, grouping
        )
        g = 0.048 / den
        x = 10 ** (g / 2.5) - 1
        print(
            "optimal crossings",
            "by_host" if grouping else "by_star",
            "L",
            num * g,
            "ratio",
            num / den,
            "x",
            x,
            "second",
            int(flags.sum()),
            "of",
            len(flags),
        )
        if grouping:
            print(
                "second hosts",
                [sorted(active)[i] for i, flag in enumerate(flags) if flag],
            )
        else:
            injection = np.zeros(3215)
            for idx, second in zip(choices, flags, strict=True):
                injection[idx] = (b2 if second else b3)[idx] * g
            direct = cep_fit(injection)
            host_q = dict(zip(sorted(hosts), direct[:37], strict=True))
            direct_l = (
                sum(T[j] * host_q[h] for j, h in enumerate(PANEL)) / U
                - sum(host_q[h] for h in CONTROL) / 2
            )
            direct_c = sum(weights[h] * host_q[h] for h in hosts)
            np.testing.assert_allclose(
                [direct_l, direct_c], [num * g, 0.048], rtol=0, atol=2e-12
            )
            qr_error = qr_check(r22, injection, direct)
            reference = {h: g * 4.5 * (h in active) for h in hosts}
            print(
                "direct refit L",
                direct_l,
                "C_pos",
                direct_c,
                "C_R22_joint",
                -all_fit(injection)[42],
                "control offsets",
                [host_q[h] for h in CONTROL],
                "max deviation from common step",
                max(abs(host_q[h] - reference[h]) for h in hosts),
                "QR max difference",
                qr_error,
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    args = p.parse_args()
    run(args.r22, args.pp)
