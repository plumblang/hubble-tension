"""All radial pairs and a simultaneous Gaussian shape test with the scale removed."""

from itertools import combinations

import numpy as np
from scipy.stats import chi2

from contest import KEYS
from direct import P95, fieller, limits
from joint import MAIN, Bench, load_results
from joint_shape import nuisance
from releases import DH, options, write


def joint(b, g, j):
    # This vector has n-1 contrasts. Evaluated at the true shape the unknown
    # normalization cancels, with no propagation of errors through division.
    A = np.delete(np.eye(len(g)) - np.outer(g / g[j], np.eye(len(g))[j]), j, axis=0)
    d = A @ b.y
    value = d @ np.linalg.solve(A @ b.cov @ A.T, d)
    if abs(nuisance(b, g)[0] - value) > 1e-6:
        raise ValueError("amplitude and contrast tests disagree")
    return value


def sets(b):
    yield "clock", b.study.cc, False
    for label in (
        "narrow",
        "expanded",
        "official",
        "unified",
        "narrow_split",
        "dr16_bao",
        "dr16_plus",
    ):
        g = b.blocks[label]
        yield label, g.subset(g.role == DH), True


def run(b):
    rows, joint_tests, targets = [], [], []
    choices = ("expanded", "absent_rulers")
    points = {
        (s, tag): load_results(b.args.out, s, tag, b.panel(s, tag))
        for s in MAIN
        for tag in choices
    }
    for name, g, inverse in sets(b):
        g = g.subset(np.argsort(g.z))
        n = len(g.z)
        crit = chi2.ppf(0.95, n - 1)
        pivot = np.argmin(abs(g.z - 0.7))
        for i, j in combinations(range(n), 2):
            idx = [j, i] if inverse else [i, j]
            y = g.y[idx]
            c = g.cov[np.ix_(idx, idx)]
            z = tuple(g.z[[i, j]])
            estimate = y[0] / y[1]
            point = fieller(y, c, P95)
            try:
                bounds = fieller(y, c, crit)
            except ValueError:
                if np.all(y**2 > crit * np.diag(c)):
                    raise
                bounds = ["", ""]
            rows.append(
                [name, *z, estimate, *fieller(y, c, 1.0), *point, crit, *bounds]
            )
            if name == "narrow" and i == pivot and z[1] in (1.299, 1.49):
                target = (0.7, round(z[1], 1))
                correction = limits(z, target=target)
                for rho in (0.0, -1.0):
                    a = fieller(y, c, P95, rho)
                    targets.append([*z, *target, rho, estimate, *a, *(a * correction)])
        for sample in MAIN:
            # For a held-out shape score use only clocks+SN to predict the
            # ruler. The clock rows below are in-sample diagnostics.
            for label in choices:
                if not inverse and label == "absent_rulers":
                    continue
                for k in KEYS:
                    r = points[sample, label][k]
                    v = r.model.evaluate(g.z, r.theta)[0]
                    value = joint(g, v if inverse else 1 / v, pivot)
                    joint_tests.append([sample, label, name, k, n, n - 1, value, crit])
    write(
        b.args.out / "pairs.csv",
        "data z0 z1 R low1 high1 low95 high95 joint_critical joint_low joint_high",
        rows,
    )
    write(
        b.args.out / "pair_targets.csv",
        "z0 z1 a b rho native low95 high95 target_low target_high",
        targets,
    )
    write(
        b.args.out / "pair_shape.csv",
        "sample training data model n rank chi2 joint_critical",
        joint_tests,
    )


if __name__ == "__main__":
    run(Bench(options()))
