"""Design-only metallicity transport and threshold checks for screened anchors."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.stats import wasserstein_distance

from population import CONTROL, PANEL, R22_HASH, T, U, checked


ANCHORS = ("N4258", "LMC")
ALL = PANEL + CONTROL + ANCHORS
SHARE = dict(zip(PANEL, np.asarray(T, float) / float(U), strict=True))


@dataclass
class Sample:
    indices: np.ndarray
    host: np.ndarray
    note: np.ndarray
    sign: np.ndarray
    features: np.ndarray  # FITS log(P/10 d), printed color, FITS [O/H]

    @property
    def metal(self):
        return self.features[:, 2]


def load(directory):
    table = [
        line.split("&")
        for line in (checked(directory / "table2.tex", R22_HASH["table2.tex"]))
        .read_text()
        .splitlines()[8:3138]
    ]
    if len(table) != 3130 or any(len(row) != 11 for row in table):
        raise ValueError("unexpected Table 2 rows")
    x = fits.getdata(
        checked(
            directory / "alll_shoes_ceph_topantheonwt6.0_112221.fits",
            R22_HASH["alll_shoes_ceph_topantheonwt6.0_112221.fits"],
        )
    )[:, :3130].T.astype(float)
    host = np.array([row[0].strip() for row in table])
    note = np.array([row[10].strip().rstrip("\\") for row in table])
    hosts = sorted(set(host[:2150]))
    if len(hosts) != 37:
        raise ValueError("unexpected SN host set")
    np.testing.assert_array_equal(x[:2150, :37], host[:2150, None] == hosts)
    np.testing.assert_array_equal(x[:, 37], host == "N4258")
    np.testing.assert_array_equal(x[:, 39], np.isin(host, ("LMC", "SMC")))
    np.testing.assert_array_equal(x[:, 40], host == "M31")
    np.testing.assert_array_equal(x[:, 45], note == "GRND")
    np.testing.assert_array_equal(x[:, 38], 1)
    colour = np.array([float(row[5]) for row in table])
    return host, note, np.column_stack((x[:, 41], colour, x[:, 43]))


def select(data, controls, ground=False):
    host, note, features = data
    take = np.isin(host, PANEL + tuple(controls)) & (
        (host != "LMC") | (note == "HST") | ground
    )
    indices = np.flatnonzero(take)
    h = host[indices]
    return Sample(
        indices,
        h,
        note[indices],
        np.where(np.isin(h, PANEL), 1.0, -1.0),
        features[indices],
    )


def cdf_matrix(sample):
    z = sample.metal
    values = np.unique(z)
    order = np.argsort(z, kind="stable")
    counts = np.searchsorted(z[order], values[:-1], side="right")
    rows = np.repeat(np.arange(len(counts)), counts)
    cols = np.concatenate([order[:k] for k in counts])
    cdf = sparse.coo_matrix(
        (sample.sign[cols], (rows, cols)), shape=(len(counts), len(z))
    ).tocsr()
    return cdf, np.diff(values), values


def equalities(sample, controls, equal_old=False, fixed=None, quadratic=False):
    a = [(sample.host == h).astype(float) for h in PANEL]
    b = [SHARE[h] for h in PANEL]
    a.append((sample.sign < 0).astype(float))
    b.append(1.0)
    x = sample.features
    features = [x[:, j] for j in range(3)]
    if quadratic:
        features += [x[:, j] ** 2 for j in range(3)] + [
            x[:, 0] * x[:, 1],
            x[:, 0] * x[:, 2],
            x[:, 1] * x[:, 2],
        ]
    a += [sample.sign * v for v in features]
    b += [0.0] * len(features)
    if equal_old:
        a.append(
            (sample.host == CONTROL[0]).astype(float)
            - (sample.host == CONTROL[1]).astype(float)
        )
        b.append(0.0)
    if fixed:
        for h in controls:
            a.append((sample.host == h).astype(float))
            b.append(fixed[h])
    return sparse.csr_matrix(np.asarray(a)), np.asarray(b)


def solve(
    sample,
    controls,
    kind="w1",
    *,
    equal_old=False,
    fixed=None,
    w1_limit=None,
    quadratic=False,
):
    if w1_limit is not None and (kind != "ks" or not 0 <= w1_limit < np.inf):
        raise ValueError("specify a nonnegative transport limit only with ks")
    f, dx, values = cdf_matrix(sample)
    a, b = equalities(sample, controls, equal_old, fixed, quadratic)
    n, k = len(sample.host), len(dx)
    eye = sparse.eye(k, format="csr")
    if kind == "w1":
        upper = sparse.vstack(
            (sparse.hstack((f, -eye)), sparse.hstack((-f, -eye))), format="csr"
        )
        cost = np.r_[np.zeros(n), dx]
    elif kind == "ks" and w1_limit is None:
        neg = -sparse.csr_matrix(np.ones((k, 1)))
        upper = sparse.vstack(
            (sparse.hstack((f, neg)), sparse.hstack((-f, neg))), format="csr"
        )
        cost = np.r_[np.zeros(n), 1.0]
    elif kind == "ks":
        zero = sparse.csr_matrix((k, 1))
        neg = -sparse.csr_matrix(np.ones((k, 1)))
        upper = sparse.vstack(
            (
                sparse.hstack((f, -eye, zero)),
                sparse.hstack((-f, -eye, zero)),
                sparse.hstack((f, sparse.csr_matrix((k, k)), neg)),
                sparse.hstack((-f, sparse.csr_matrix((k, k)), neg)),
                sparse.hstack(
                    (
                        sparse.csr_matrix((1, n)),
                        sparse.csr_matrix(dx[None, :]),
                        sparse.csr_matrix((1, 1)),
                    )
                ),
            ),
            format="csr",
        )
        cost = np.r_[np.zeros(n + k), 1.0]
    else:
        raise ValueError(kind)
    rhs = np.zeros(upper.shape[0])
    if w1_limit is not None:
        rhs[-1] = w1_limit
    eq = sparse.hstack(
        (a, sparse.csr_matrix((a.shape[0], len(cost) - n))), format="csr"
    )
    result = linprog(
        cost, A_ub=upper, b_ub=rhs, A_eq=eq, b_eq=b, bounds=(0, None), method="highs"
    )
    if not result.success:
        raise ValueError(result.message)
    weights = result.x[:n]
    cdf = f @ weights
    w1 = float(dx @ abs(cdf))
    independent = wasserstein_distance(
        sample.metal[sample.sign > 0],
        sample.metal[sample.sign < 0],
        u_weights=weights[sample.sign > 0],
        v_weights=weights[sample.sign < 0],
    )
    if abs(w1 - independent) > 1e-10 or max(abs(a @ weights - b)) > 1e-7:
        raise ValueError("transport or balance failed independent check")
    score = w1 if kind == "w1" else max(abs(cdf))
    if abs(score - result.fun) > 1e-8 or (
        w1_limit is not None and w1 > w1_limit + 1e-9
    ):
        raise ValueError("objective or transport limit mismatch")
    dual = float(b @ result.eqlin.marginals + rhs @ result.ineqlin.marginals)
    if abs(dual - result.fun) > 1e-7:
        raise ValueError("LP dual gap")
    return {
        "weights": weights,
        "w1": w1,
        "ks": float(max(abs(cdf))),
        "ks_at": float(values[np.argmax(abs(cdf))]),
        "objective": float(result.fun),
        "dual_gap": float(abs(dual - result.fun)),
        "balance_error": float(max(abs(a @ weights - b))),
        "shares": {h: float(sum(weights[sample.host == h])) for h in controls},
        "active": int(sum(weights > 1e-8)),
    }


def capped(sample, controls, fixed, w1_limit=0.005):
    f, dx, _ = cdf_matrix(sample)
    a, b = equalities(sample, controls, fixed=fixed)
    n, k = len(sample.host), len(dx)
    base = np.zeros(n)
    for h, mass in list(SHARE.items()) + list(fixed.items()):
        mask = sample.host == h
        base[mask] = mass / sum(mask)
    eye = sparse.eye(k, format="csr")
    zero = sparse.csr_matrix((k, 1))
    capcol = sparse.csr_matrix(
        (-base, (np.arange(n), np.zeros(n, dtype=int))), shape=(n, 1)
    )
    upper = sparse.vstack(
        (
            sparse.hstack((f, -eye, zero)),
            sparse.hstack((-f, -eye, zero)),
            sparse.hstack((sparse.eye(n), sparse.csr_matrix((n, k)), capcol)),
            sparse.hstack(
                (
                    sparse.csr_matrix((1, n)),
                    sparse.csr_matrix(dx[None, :]),
                    sparse.csr_matrix((1, 1)),
                )
            ),
        ),
        format="csr",
    )
    rhs = np.r_[np.zeros(2 * k + n), w1_limit]
    eq = sparse.hstack((a, sparse.csr_matrix((a.shape[0], k + 1))), format="csr")
    result = linprog(
        np.r_[np.zeros(n + k), 1.0],
        A_ub=upper,
        b_ub=rhs,
        A_eq=eq,
        b_eq=b,
        bounds=[(0, None)] * (n + k) + [(1, None)],
        method="highs",
    )
    if not result.success:
        raise ValueError(result.message)
    w = result.x[:n]
    if (
        max(abs(a @ w - b)) > 1e-7
        or dx @ abs(f @ w) > w1_limit + 1e-7
        or max(w - base * result.x[-1]) > 1e-8
    ):
        raise ValueError("capped witness invalid")
    return {
        "weights": w,
        "cap": float(result.x[-1]),
        "w1": float(dx @ abs(f @ w)),
        "ks": float(max(abs(f @ w))),
        "active": int(sum(w > 1e-8)),
        "target_ess": float(1 / sum(w[sample.sign > 0] ** 2)),
        "control_ess": float(1 / sum(w[sample.sign < 0] ** 2)),
        "period_w1": float(
            wasserstein_distance(
                sample.features[sample.sign > 0, 0],
                sample.features[sample.sign < 0, 0],
                u_weights=w[sample.sign > 0],
                v_weights=w[sample.sign < 0],
            )
        ),
        "colour_w1": float(
            wasserstein_distance(
                sample.features[sample.sign > 0, 1],
                sample.features[sample.sign < 0, 1],
                u_weights=w[sample.sign > 0],
                v_weights=w[sample.sign < 0],
            )
        ),
        "shares": {h: float(sum(w[sample.host == h])) for h in controls},
    }


def report(directory):
    data = load(directory)
    cases = {}
    for label, controls, ground, equal in (
        ("original", CONTROL, False, False),
        ("ngc4258", CONTROL + ("N4258",), False, False),
        ("lmc_hst", CONTROL + ("LMC",), False, False),
        ("both_hst", CONTROL + ANCHORS, False, False),
        ("both_hst_equal_old", CONTROL + ANCHORS, False, True),
        ("both_lmc_ground_allowed", CONTROL + ANCHORS, True, False),
    ):
        sample = select(data, controls, ground)
        cases[label] = solve(
            sample,
            controls,
            equal_old=equal,
            fixed={h: 0.5 for h in CONTROL} if label == "original" else None,
        )
        cases[label]["ground_lmc_loading"] = float(
            sum(
                cases[label]["weights"][
                    (sample.host == "LMC") & (sample.note == "GRND")
                ]
            )
        )
    sample = select(data, CONTROL + ANCHORS)
    fixed = cases["both_hst"]["shares"]
    cap = capped(sample, CONTROL + ANCHORS, fixed)
    robust = solve(sample, CONTROL + ANCHORS, "ks")
    robust_w1 = solve(sample, CONTROL + ANCHORS, "ks", w1_limit=0.005)
    one_atom = float(sample.metal[sample.host == "LMC"][0])
    if not (
        np.all(sample.metal[sample.host == "LMC"] == one_atom)
        and not np.any(sample.metal[sample.sign > 0] == one_atom)
        and one_atom < max(sample.metal[sample.host == "N7250"]) < -0.25
        and min(sample.metal[(sample.sign < 0) & (sample.host != "LMC")]) > -0.25
        and abs(robust["ks"] - SHARE["N7250"] / 3) < 1e-9
    ):
        raise ValueError("threshold construction does not match the stellar sample")
    tail = sum(
        SHARE[h]
        * float(np.maximum(one_atom - sample.metal[sample.host == h], 0).mean())
        for h in PANEL
    )
    v = fits.getdata(
        checked(
            directory / "allc_shoes_ceph_topantheonwt6.0_112221.fits",
            R22_HASH["allc_shoes_ceph_topantheonwt6.0_112221.fits"],
        )
    )
    design = fits.getdata(directory / "alll_shoes_ceph_topantheonwt6.0_112221.fits")
    prior_rows = np.arange(3213, 3215)
    np.testing.assert_array_equal(design[[37, 39]][:, prior_rows], np.eye(2))
    if design[45, 3211] != 1:
        raise ValueError("ground zero point index")
    signed = sample.sign * cap["weights"]
    raw_sigma = float(
        np.sqrt(signed @ v[np.ix_(sample.indices, sample.indices)] @ signed)
    )
    prior = float(
        np.sqrt(
            fixed["N4258"] ** 2 * v[3213, 3213]
            + fixed["LMC"] ** 2 * v[3214, 3214]
            + 2 * fixed["N4258"] * fixed["LMC"] * v[3213, 3214]
        )
    )
    out = {
        "cases": cases,
        "capped": cap,
        "minimax_ks": robust,
        "minimax_ks_with_w1_005": robust_w1,
        "minimax_ks_analytic_lower": SHARE["N7250"] / 3,
        "lmc_atom": one_atom,
        "tail_floor_coefficient": tail,
        "lmc_atom_tv_lower": fixed["LMC"],
        "lmc_atom_ks_lower": fixed["LMC"] / 2,
        "released_raw_cepheid_sigma": raw_sigma,
        "released_anchor_prior_scale": prior,
        "released_ground_zero_point_sigma": float(np.sqrt(v[3211, 3211])),
    }
    for item in out["cases"].values():
        item.pop("weights")
    for key in ("capped", "minimax_ks", "minimax_ks_with_w1_005"):
        out[key].pop("weights")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "r22", type=Path, help="directory containing pinned Table 2 and R22 FITS files"
    )
    args = parser.parse_args()
    print(json.dumps(report(args.r22), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
