"""Hold the light-curve selection fixed when comparing Pantheon+ with R22."""

import argparse
from collections import Counter
import csv
import io
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, qr, solve_triangular

from calibrators import EDGE, HERE, inputs
import projection as r22


def compress(data):
    """Refit without SNe, then propagate the complete host covariance."""
    y, x, cov, labels = data[:4]
    sn = x[:, 42] == 1
    np.testing.assert_array_equal(np.flatnonzero(sn), np.arange(3130, 3207))
    np.testing.assert_array_equal(cov[np.ix_(sn, ~sn)], 0)
    hosts = np.array(sorted(set(labels)))
    design = x[sn, :37]
    names = hosts[np.argmax(design, axis=1)]
    np.testing.assert_array_equal(design, names[:, None] == hosts)
    non_sn = np.delete(x[~sn], 42, axis=1)
    lower = cholesky(cov[np.ix_(~sn, ~sn)], lower=True)
    q, r = qr(solve_triangular(lower, non_sn, lower=True), mode="economic")
    # Stellar distance as a linear functional of the non-SN observations.
    op = solve_triangular(lower.T, q) @ solve_triangular(
        r.T, np.eye(r.shape[0])[:, :37], lower=True
    )
    np.testing.assert_allclose(op.T @ non_sn, np.eye(45)[:37], rtol=0, atol=2e-12)
    projection = design @ op.T
    response = y[sn] - projection @ y[~sn]
    v = cov[np.ix_(sn, sn)] + projection @ cov[np.ix_(~sn, ~sn)] @ projection.T
    return response, v, names, projection[:, :2150]


def intercept(y, v, names, keep):
    idx = np.flatnonzero(np.isin(names, list(keep)))
    w = cho_solve(cho_factor(v[np.ix_(idx, idx)]), np.ones(len(idx)))
    var = 1 / w.sum()
    weight = np.zeros(len(y))
    weight[idx] = w * var
    return weight @ y, var, weight


def weight_interval(base, other, hosts):
    y, v, names = base
    ry, rv, rnames = other
    b, _, weights = intercept(y, v, names, hosts)
    ref, _, _ = intercept(ry, rv, rnames, hosts)
    lo = hi = 0
    for host in sorted(hosts):
        w = np.sort(weights[names == host])
        values = np.sort(ry[rnames == host])
        lo += w @ values[::-1]
        hi += w @ values
    return np.array([lo - ref, hi - ref, b - hi, b - lo])


def compare(pp, shoes, stream):
    reference = r22.inputs(shoes)
    ry, rv, rnames, operator = compress(reference)
    nominal = inputs(pp)
    alternate = inputs(pp, True)
    y, v, names, _, controls, _, _ = nominal
    if controls != reference[4] or Counter(names) != Counter(rnames):
        raise ValueError("unmatched host sets")
    np.testing.assert_array_equal(alternate[0], y)
    np.testing.assert_array_equal(alternate[2], names)
    hosts = set(names)
    ref = r22.gls(*reference[:3], reference[-1]["calibrator"])
    rfull, rvar, _ = intercept(ry, rv, rnames, hosts)
    np.testing.assert_allclose(
        [rfull, rvar], [ref.mean, ref.variance], atol=5e-12, rtol=0
    )
    star = r22.gls(*reference[:3], reference[-1][EDGE])
    known = r22.contrast(ref, star, reference[2])
    np.testing.assert_allclose(known, [0.06266168, 0.05912524], atol=5e-9, rtol=0)
    focus = controls[EDGE]
    rsub, rvsub, rweights = intercept(ry, rv, rnames, focus)
    keep = np.ones(len(reference[0]), dtype=bool)
    keep[3130:3207] = np.isin(rnames, list(focus))
    direct = r22.gls(*reference[:3], np.flatnonzero(keep))
    np.testing.assert_allclose(
        [rsub, rvsub], [direct.mean, direct.variance], rtol=0, atol=5e-12
    )
    leakage = rweights @ operator
    stars = reference[3]
    outside = leakage[~np.isin(stars, list(focus))]
    for host in hosts:
        np.testing.assert_allclose(
            leakage[stars == host].sum(),
            rweights[rnames == host].sum(),
            rtol=0,
            atol=3e-13,
        )
    np.testing.assert_allclose(abs(outside).sum(), 0.411185, atol=1e-6, rtol=0)
    print(
        f"R22 direct fit with restricted Cepheids {known[0]:.9f} ± {known[1]:.9f} mag"
    )
    print(
        f"Absolute derivative sum on excluded hosts after SN restriction {abs(outside).sum():.9f}"
    )
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        [
            "mask",
            "calibration",
            "full",
            "control",
            "difference",
            "sigma",
            "N1365_weight",
        ]
    )
    for label, experiment in [
        ("r22_sn_subset", (ry, rv, rnames)),
        ("pp_published", (y - 19, v, names)),
        ("pp_alternative", (y - 19, alternate[1], names)),
    ]:
        full, var, _ = intercept(*experiment, hosts)
        for key, subset in controls.items():
            sub, subvar, w = intercept(*experiment, subset)
            values = (
                full,
                sub,
                full - sub,
                np.sqrt(subvar - var),
                w[experiment[2] == "N1365"].sum(),
            )
            writer.writerow([key, label, *(f"{v:.9f}" for v in values)])
            if key == EDGE:
                print(label, " ".join(f"{v:.8f}" for v in values))
                if label.startswith("pp"):
                    print(
                        "Weight and data effect ranges",
                        weight_interval(experiment, (ry, rv, rnames), focus),
                    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pp_inputs", type=Path)
    p.add_argument("r22_inputs", type=Path)
    args = p.parse_args()
    stream = io.StringIO()
    compare(args.pp_inputs, args.r22_inputs, stream)
    if stream.getvalue() != (HERE / "reductions.csv").read_text():
        raise ValueError("unexpected comparison")
