"""A dual variance bound for M101 plus NGC 3447 using the original FITS equations."""

import argparse
from fractions import Fraction as F
from pathlib import Path
from string import Template

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from release import HERE, pinned, read, require
from verify import Replay, verify_claims

U = 2**32
Q = 2**24
DELTA = F(1, 1024)


def maximum(a):
    return max(abs(int(a.min())), abs(int(a.max())))


def integer(a):
    require(np.isfinite(a).all() and np.max(abs(a)) < 2**53, "inexact conversion")
    z = a.astype(np.int64)
    require(np.array_equal(z, a), "noninteger certificate")
    return z


def check_gram(lower, factor):
    """All products and absolute partial sums fit signed int64."""
    n = len(lower)
    require(lower.shape == factor.shape == (n, n) and n > 0, "incompatible Gram axes")
    require(lower.dtype == factor.dtype == np.int64, "integer matrices required")
    require(np.array_equal(lower, lower.T), "asymmetric noise")
    scale = Q**2 // U
    require(n * maximum(factor) ** 2 + maximum(lower) * scale < 2**63, "Gram overflow")
    error = lower * scale - np.einsum("ik,jk->ij", factor, factor, optimize=False)
    require((n + 2) * maximum(error) < 2**63, "row sum overflow")
    margin = 2 * error.diagonal() - np.abs(error).sum(axis=1)
    require(int(margin.min()) >= Q**2 * DELTA, "insufficient eigenvalue bound")
    return F(int(margin.min()), Q**2)


def scale_inputs(x, v):
    require(np.array_equal(v, v.T) and (v.diagonal() > 0).all(), "invalid covariance")
    powers = -np.floor_divide(np.frexp(v.diagonal())[1] - 1, 2)
    z = np.ldexp(v, powers[None, :] + powers[:, None])
    design = np.ldexp(x, powers[:, None])
    require(
        np.array_equal(np.ldexp(z, -(powers[None, :] + powers[:, None])), v)
        and np.array_equal(np.ldexp(design, -powers[:, None]), x),
        "inexact power of two scaling",
    )
    # Subtract a whole unit per cell on the diagonal, more than the rounding error.
    lower = integer(np.rint(z * U))
    require(np.max(abs(z * U - lower)) <= 0.5, "rounding cell")
    lower[np.diag_indices(len(lower))] -= len(lower)
    return design, lower


def terms(x, lower, h, a, b):
    """Exact dual terms for any proposed a and b on the indicated grids."""
    xs, us, bs = 2**36, 2**48, 2**28
    y = [0] * len(x)
    design = integer(x * xs)
    alpha = integer(np.rint(a * us)).tolist()
    beta = integer(np.rint(b * bs))
    require(len(lower) * maximum(lower) < 2**63, "matrix norm overflow")
    require(
        int(np.abs(lower).sum(axis=1).max()) * maximum(beta) < 2**63, "dual overflow"
    )
    for i, j in zip(*np.nonzero(design), strict=True):
        y[i] += int(design[i, j]) * alpha[j]
    vb = (lower @ beta).tolist()
    s = xs * us
    error = [g - m * (s // (U * bs)) for g, m in zip(y, vb, strict=True)]

    def dot(left, right):
        return sum(i * j for i, j in zip(left, right, strict=True))

    return (
        F(dot(h, alpha), us),
        F(dot(beta.tolist(), vb), U * bs**2),
        F(dot(beta.tolist(), error), bs * s),
        F(dot(error, error), s**2),
    )


def bound(values):
    ha, bb, br, rr = values
    return 2 * ha - bb - 2 * br - rr / DELTA


def certify(x, noise, h):
    design, lower = scale_inputs(x, noise)
    # Floating point proposes the three witnesses. Only integer checks justify the bound.
    covariance = lower / U
    gram = np.linalg.cholesky(covariance - 2 * float(DELTA) * np.eye(len(x)))
    margin = check_gram(lower, integer(np.rint(gram * Q)))
    dual = cho_solve(cho_factor(covariance), design)
    a = np.linalg.solve(design.T @ dual, h)
    values = terms(design, lower, h, a, dual @ a)
    print(
        "Scaled Gram residual margin",
        float(margin),
        "certified floor",
        float(bound(values)),
    )
    return values


def check_keys(data, pp):
    h = [0] * 45
    groups = []
    for host, event, z, axis, sigma in (
        ("M101", "2011fe", "0.00122", [0, 1], "0.041"),
        ("N3447", "2012ht", "0.00465", [19, 20], "0.034"),
    ):
        i = data.hosts.index(host)
        h[i] = 1
        require(data.table6[i, 1] == float(sigma), "wrong R22 error")
        require(
            [k for k, row in enumerate(data.rows) if F(row["zHD"]) == F(z)] == axis
            and all(data.rows[k]["CID"] == event for k in axis)
            and data.indices[data.incidence[:, i] == 1].tolist() == axis,
            "different tie group or host",
        )
        groups.append(axis)
    keys = {(i, j) for i in groups[0] for j in groups[1]}
    keys |= {(j, i) for i, j in keys}
    with pinned(pp, "Pantheon+SH0ES_STATONLY.cov").open() as stream:
        require(next(stream).strip() == "1701", "matrix dimensions")
        for k, line in enumerate(stream):
            index = divmod(k, 1701)
            if index in keys:
                require(line.strip() == "0.00027531", "changed cross entry")
                keys.remove(index)
                if not keys:
                    break
    require(not keys, "missing cross entries")
    return h


def stage(root, values):
    # Supply only outward-rounded scalars to the exact Plumb check.
    def outward(x, up):
        n = (x.numerator * 10**16) // x.denominator + int(up)
        return ("-" if n < 0 else "") + f"{abs(n) // 10**16}.{abs(n) % 10**16:016d}"

    numbers = {
        k: outward(v, k != "ha")
        for k, v in zip(("ha", "bb", "br", "rr"), values, strict=True)
    }
    reduced = bound([F(t) for t in numbers.values()])
    require(F("0.00349482") < reduced <= bound(values), "insufficient outward bound")
    print("Outward terms", numbers, "lower bound", float(reduced))
    root.mkdir()
    module = Template((HERE / "host_sum.plumb.in").read_text()).substitute(numbers)
    (root / "host_sum.plumb").write_text(module)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plumb", "r22", "pp", "work"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    data = read(args.r22, args.pp)
    h = check_keys(data, args.pp)
    values = certify(data.design, data.noise, h)
    work = args.work.resolve()
    work.mkdir(parents=True)
    root = work / "test"
    stage(root, values)
    for replay in (False, True):
        run = Replay(args.plumb.resolve(), work, replay)
        if not replay:
            run.run(root, "lock")
        body = run.receipt(root, "pair", "check", "host_sum.plumb")
        verify_claims(
            body,
            {
                "minimum": "conditional_result",
                "joint_caps": "conflict",
                "cross_needed": "conditional_result",
                "zero_floor": "domain_violation",
            },
        )
    print("Plumb verified and replayed the pair bounds, conflict and refusal")


if __name__ == "__main__":
    main()
