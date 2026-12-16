"""Certify six linear functionals of the 3,138-row calibration fit."""

from fractions import Fraction as F
import math
import shutil
import sys

from astropy.io import fits
import numpy as np
from scipy.linalg import cho_factor, cho_solve

from population import HERE, SCREEN, R22_HASH, checked

sys.path.insert(0, str(SCREEN))
from geometric import (
    PANEL,
    ROUNDED,
    CONTROL,
    axis,
    execute,
    receipt,
    reductions,
    use_data,
)  # noqa: E402

STARS = 2150
GRID = 10**16
SCALE = 144
NAMES = ("positional", "q00", "q01", "q10", "q11")
FLOOR = F(1, 10**9)


def system(r22):
    def array(kind):
        name = f"all{kind}_shoes_ceph_topantheonwt6.0_112221.fits"
        return fits.getdata(checked(r22 / name, R22_HASH[name])).astype(float)

    design = array("l")[:46, :3215].T
    keep = np.flatnonzero(design[:, 42] == 0)
    np.testing.assert_array_equal(keep, np.r_[0:3130, 3207:3215])
    x = np.delete(design[keep], 42, axis=1)
    v = array("c")[np.ix_(keep, keep)]
    np.testing.assert_array_equal(x[:, :37].sum(axis=1), np.arange(len(x)) < STARS)
    np.testing.assert_array_equal(v, v.T)
    for a in x, v:
        np.testing.assert_array_equal(a.astype(np.float32), a)
        if not np.isfinite(a).all():
            raise ValueError("nonfinite design")
    return x, v, keep


def stage_operator(work, x, v, keep):
    folder = work / "data"
    folder.mkdir(parents=True)
    (work / "projection.plumb").write_bytes((HERE / "projection.plumb.in").read_bytes())
    columns = [f"beta_{j:02d}" for j in range(46) if j != 42]
    axis(folder, "columns", columns, "r22.coefficient")
    axis(folder, "samples", [f"r22_{i:04d}" for i in keep], "r22.equation")
    s = (keep < STARS).astype(float)
    for name, value in (("design", x.T), ("metric", v), ("synthetic", s)):
        image = value.astype(">f4")
        np.testing.assert_array_equal(image, value)
        fits.writeto(folder / f"{name}.fits", image)


def verify_run(work, binary, root, program, replay):
    use_data(root)
    target = program + ".plumb"
    out = "runs/" + program
    reviewed = HERE / (program + ".lock")
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed workspace")
    execute(binary, work, "lock", "--check", ".")
    if replay:
        execute(binary, work, "replay", out, "--target", target)
    else:
        execute(binary, work, "validate", ".")
        execute(binary, work, "check", "--locked", target, "--out", out)
    return receipt(work, program)


def verify_projection(result):
    if len(result) != 1:
        raise ValueError("expected one fit")
    m = next(iter(result.values()))["measures"]
    if (
        F(m["spd.m"]) < FLOOR
        or F(m["chi2_min"]["hi"]) > F(1, 10000)
        or int(m["dof"]) != 3093
    ):
        raise ValueError("unusable projection certificate")
    for j in range(46):
        if j == 42:
            continue
        val = m[f"qhat.beta_{j:02d}"]
        if not F(val["lo"]) <= int(j < 37) <= F(val["hi"]):
            raise ValueError("wrong unit step or inconsistent parameter order")


def directions(pp, root):
    weights, _, _ = reductions(pp, root)
    hosts = sorted(weights["positional"])
    t = dict(zip(PANEL, ROUNDED, strict=True))
    c = {h: -F(1, 2) if h in CONTROL else F(t.get(h, 0), sum(ROUNDED)) for h in hosts}
    if set(weights) != set(NAMES) or sum(c.values()) != 0 or len(hosts) != 37:
        raise ValueError("unexpected design")
    rows = [
        [d[h] for h in hosts] + [F(0)] * 8 for d in (c, *(weights[k] for k in NAMES))
    ]
    return hosts, rows


def integral(a, power):
    expanded = np.ldexp(a, power)
    if not np.isfinite(expanded).all() or not np.array_equal(
        expanded, np.trunc(expanded)
    ):
        raise ValueError("not a dyadic matrix on the requested grid")
    return np.frompyfunc(int, 1, 1)(expanded)


def scales(x, v):
    # Seven pure constraints fix seven columns. A row per host and one
    # M31 row have the identity on the other 38, with at most four extras.
    free = np.r_[0:37, 40]
    fixed = np.array([37, 38, 39, 41, 42, 43, 44])
    rows = np.r_[np.argmax(x[:STARS, :37], axis=0), 2593]
    pure = x[-7:, :]
    np.testing.assert_array_equal(pure[:, free], 0)
    np.testing.assert_array_equal(pure[:, fixed].sum(axis=0), 1)
    np.testing.assert_array_equal(pure[:, fixed].sum(axis=1), 1)
    np.testing.assert_array_equal(pure[:, fixed], pure[:, fixed] == 1)
    np.testing.assert_array_equal(x[rows][:, free], np.eye(38))
    if any(sum(abs(F(float(a))) for a in x[i, fixed]) > 4 for i in rows):
        raise ValueError("invalid coefficient bound")
    diag = np.diag(v)
    if diag.min() <= 0 or diag.max() > 100:
        raise ValueError("invalid scale")
    # Using 1 instead of a subunit diagonal factor only widens the radius.
    d = [1 << max(0, -((math.frexp(float(a))[1] - 1) // 2)) for a in diag]
    if sum(z * z for z in d[:STARS]) * F("5.17") ** 2 > FLOOR * 10**16:
        raise ValueError("invalid signal bound")
    return d


def residuals(x, v, z, h, target, *, precision=SCALE):
    # 2^-64 covers these two checked binary32 arrays, including their
    # smallest nonzero entries. Products below are arbitrary-size integers.
    scale = 64
    unit = 1 << (scale + precision)
    xx = integral(x, scale)
    defect = target - xx.T @ z * F(1, unit)
    error = -(xx @ h)
    for i in range(0, len(v), 96):
        error[i : i + 96] += integral(v[i : i + 96], scale) @ z
    return defect, error, unit


def verify_error(d, defect, error, unit):
    if len(d) != len(error) or defect.shape[1] != error.shape[1]:
        raise ValueError("inconsistent KKT dimensions")
    for f, e in zip(defect.T, error.T, strict=True):
        remaining = F(1, 10**12) - 50 * 10**8 * sum(map(abs, f))
        norm = sum((a * k) ** 2 for a, k in zip(d, e, strict=True))
        if remaining <= 0 or norm * 10**16 >= FLOOR * (remaining * unit) ** 2:
            raise ValueError("insufficient dual precision")


def certified(x, v, directions):
    d = scales(x, v)
    target = np.array(directions, dtype=object).T
    factor = cho_factor(v, lower=True)
    a = cho_solve(factor, x)
    g = cho_factor(x.T @ a, lower=True)
    h0 = cho_solve(g, target.astype(float))
    z = integral(a @ h0, SCALE)
    h = integral(h0, SCALE)
    f, e, unit = residuals(x, v, z, h, target)
    # One iterative refinement. Add the correction as integers so no
    # guard digits disappear when rounding back to binary64.
    u = cho_solve(factor, np.ldexp(e.astype(float), -(unit.bit_length() - 1)))
    dh = cho_solve(g, f.astype(float) + x.T @ u)
    h += integral(dh, SCALE)
    z += integral(a @ dh - u, SCALE)
    f, e, unit = residuals(x, v, z, h, target)
    verify_error(d, f, e, unit)
    return ((z[:STARS].T * GRID + (1 << (SCALE - 1))) // (1 << SCALE)).tolist()
