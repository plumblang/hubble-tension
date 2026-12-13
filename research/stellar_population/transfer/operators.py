"""Adversarial distance responses with a common intercept calibration and covariance."""

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
import io
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.linalg import cho_factor, cho_solve, solve_triangular
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import central_check as c  # noqa: E402
import crosswalk as cw  # noqa: E402
import injection as inj  # noqa: E402

LOCK = "6677cc7ed86671ca94d284368206102c40dbe13df4e04c0db7931ea7478daa1a"
GAIN = 0.013016833994011608
MB = -19.3843203
SCALE = 0.95
COVS = ("STATONLY", "STAT+SYS")
require = c.require


def sym(m):
    return (m + m.T) * 0.5


def solve(a, b):
    return cho_solve(cho_factor(a, lower=True), b)


def blocks(pp, idx, tag):
    name = f"Pantheon+SH0ES_{tag}.cov"
    raw = np.fromfile(cw.checked(pp / name, cw.PP_PINS[name]), sep=" ")
    require(
        len(raw) == 1 + 1701**2 and raw[0] == 1701 and np.isfinite(raw).all(),
        "bad covariance",
    )
    full = sym(raw[1:].reshape(1701, 1701))
    other = np.setdiff1d(np.arange(1701), idx)
    require(len(idx) == 77 and len(other) == 1624, "bad curve split")
    block = full[np.ix_(idx, idx)]
    cross = full[np.ix_(idx, other)]
    return block, sym(block - cross @ solve(full[np.ix_(other, other)], cross.T))


def allowance(block, lift, base):
    value = sym(solve(lift.T @ solve(block, lift), np.eye(lift.shape[1])) - base)
    np.linalg.cholesky(value)
    return value


def unit(vector):
    n = np.linalg.norm(vector)
    require(np.isfinite(n) and n > 1e-10, "unidentified residual direction")
    return vector / n


@dataclass
class Study:
    hosts: tuple
    screened: np.ndarray
    x: np.ndarray
    z: np.ndarray
    s: np.ndarray
    d: np.ndarray
    baseline: np.ndarray
    base_fit: np.ndarray
    residual: np.ndarray
    weight: np.ndarray
    lift: np.ndarray
    blocks: dict
    budgets: dict
    mean: float
    variance: float

    @property
    def limit(self):
        return self.mean - MB - 3 * np.sqrt(self.variance)

    def score(self, correction):
        return (self.mean - MB - correction) ** 2 / self.variance

    def bounds(self, budget):
        center = self.weight @ self.base_fit @ self.s
        radius = np.linalg.norm(self.residual) * np.sqrt(
            self.weight @ budget @ self.weight
        )
        return center - radius, center + radius

    def extremum(self, fraction):
        require(-1 <= fraction <= 1, "outside linear covariance budget")
        k = self.budgets["STATONLY_full"]
        h = k @ self.weight / np.sqrt(self.weight @ k @ self.weight)
        return self.base_fit + fraction * np.outer(h, unit(self.residual))

    def verify_map(self, q):
        np.testing.assert_allclose(q @ self.x, np.eye(45)[:37], atol=5e-11, rtol=0)
        np.testing.assert_allclose(q @ self.z, self.d, atol=5e-10, rtol=0)
        addition = self.lift @ q
        slack = {
            tag: np.linalg.eigvalsh(b - addition @ addition.T)[0]
            for tag, b in self.blocks.items()
        }
        require(min(slack.values()) >= -1e-12, "negative covariance remainder")
        return q @ self.s, slack

    def constrained_min(self, leakage):
        """Find a supporting plane for the intersection with lower bounds on shifts."""
        require(0 <= leakage <= 0.001, "tested leakage range is 0 through .001 mag")
        k = self.budgets["STATONLY_full"]
        radius = np.linalg.norm(self.residual)
        cov = k * radius**2
        mu = self.base_fit @ self.s
        w = self.weight
        fixed = list(self.screened)
        floor = np.zeros(37)
        floor[fixed] = -leakage
        for _ in range(40):
            # Minimize on the ellipsoid slice where the active floors bind.
            sub = cov[np.ix_(fixed, fixed)]
            diff = floor[fixed] - mu[fixed]
            gain = solve(sub, cov[fixed]).T
            center = mu + gain @ diff
            projected = sym(cov - gain @ cov[fixed])
            alpha = np.sqrt((1 - diff @ solve(sub, diff)) / (w @ projected @ w))
            shifts = center - alpha * projected @ w
            multipliers = w + solve(cov, shifts - mu) / alpha
            if min(multipliers[fixed]) < -1e-11:
                fixed.pop(int(np.argmin(multipliers[fixed])))
                continue
            if min(shifts - floor) < -1e-11:
                fixed.append(int(np.argmin(shifts - floor)))
                continue
            require(
                alpha > 0 and max(abs(np.delete(multipliers, fixed))) < 1e-10,
                "invalid slice dual",
            )
            require(
                max(abs(multipliers * (shifts - floor))) < 1e-12,
                "failed complementarity",
            )
            require(
                abs((shifts - mu) @ solve(cov, shifts - mu) - 1) < 1e-10,
                "invalid radial constraint",
            )
            q = self.base_fit + np.outer((shifts - mu) / radius, unit(self.residual))
            actual, slack = self.verify_map(q)
            np.testing.assert_allclose(actual, shifts, atol=1e-12, rtol=0)
            require(
                slack["STAT+SYS_full"] > 0, "total covariance cuts off the minimizer"
            )
            return w @ shifts, shifts, [self.hosts[i] for i in fixed]
        raise ValueError("unresolved active set")


def build(r22, pp):
    hosts, fit, design, y = cw.r22_inputs(r22)
    table, idx, attached, _, released, _ = cw.release_table(pp)
    lift = np.array([np.asarray(hosts) == h for _, _, h, _ in attached], float)
    require(
        np.all(lift.sum(axis=1) == 1) and np.all(lift.sum(axis=0) > 0),
        "incomplete host assignment",
    )
    d = np.array([float(next(iter(released[h]))) for h in hosts])
    values = np.array(
        [float(table[i]["m_b_corr"]) - float(table[i]["CEPH_DIST"]) for i in idx]
    )
    blocks_by_key = {}
    for name in COVS:
        main, conditional = blocks(pp, idx, name)
        blocks_by_key[name] = main
        blocks_by_key[name + "_full"] = conditional
    w = solve(blocks_by_key["STAT+SYS"], np.ones(77))
    variance = 1 / w.sum()
    w = w * variance
    mean = w @ values
    require(
        abs(mean + 19.2488845401) < 5e-11 and abs(variance - 0.00090635267135) < 5e-15,
        "different calibration",
    )
    weights = lift.T @ w
    names, _, coeff, _ = inj.population(r22)
    _, _, active = inj.central_potential(r22, hosts)
    screened = np.array([i for i, h in enumerate(hosts) if h not in active])
    brightening = np.zeros(len(y))
    brightening[:2150] = np.isin(names, sorted(active)) * coeff * GAIN
    x = solve_triangular(fit.lower, design, lower=True)
    z = solve_triangular(fit.lower, y, lower=True)
    s = solve_triangular(fit.lower, brightening, lower=True)
    p = solve_triangular(fit.upper, fit.basis.T)[:37]
    e = z - fit.basis @ (fit.basis.T @ z)
    unit(e)
    r = s - fit.basis @ (fit.basis.T @ s)
    r -= e * ((r @ e) / (e @ e))
    unit(r)
    delta = d - p @ z
    q0 = p + np.outer(delta, e) / (e @ e)
    np.testing.assert_allclose(
        q0 @ q0.T, p @ p.T + np.outer(delta, delta) / (e @ e), atol=1e-13, rtol=0
    )
    budgets = {
        k: allowance(block, lift, q0 @ q0.T) for k, block in blocks_by_key.items()
    }
    return Study(
        hosts,
        screened,
        x,
        z,
        s,
        d,
        p,
        q0,
        r,
        weights,
        lift,
        blocks_by_key,
        budgets,
        mean,
        variance,
    )


def evaluate(study):
    for tag, budget in study.budgets.items():
        low, high = study.bounds(budget)
        print(f"{tag:15} {low:.12f} to {high:.12f} mag")
    for value in (-1, 1):
        study.verify_map(study.extremum(value))
    weights = study.weight
    q1, q2 = (study.extremum(t) for t in (-SCALE, SCALE))
    np.testing.assert_allclose(q1 @ q1.T, q2 @ q2.T, atol=1e-13, rtol=0)
    scores = {}
    for name, q in (("lower", q1), ("upper", q2)):
        a, slack = study.verify_map(q)
        require(min(slack.values()) > 0.0006, "interior construction changed")
        correction = weights @ a
        scores[name] = study.score(correction)
        print(
            f"{name} {correction:.12f} mag, chi2 {scores[name]:.10f}, minimum slack {min(slack.values()):.10f} mag^2"
        )
    require(scores["upper"] < 9 < scores["lower"], "no reversal")
    shifts = [q @ study.s for q in (study.baseline, q1, q2)]
    require(abs(weights @ shifts[0] - 0.048) < 1e-12, "different calibrated injection")
    require(np.all(shifts[1][study.screened] < 0), "different cross-host leakage")
    fixed = np.full(37, 4.5 * GAIN)
    fixed[study.screened] = 0
    constant = study.x[:, :37] @ fixed
    for q in (study.baseline, q1, q2):
        np.testing.assert_allclose(q @ constant, fixed, atol=1e-13, rtol=0)
    print(
        f"constant coefficient at fixed gain {weights @ fixed:.12f} mag; chi2 {study.score(weights @ fixed):.10f}"
    )
    floor, positive, fixed_hosts = study.constrained_min(0)
    require(len(fixed_hosts) == 9 and floor > study.limit, "nonnegative floor changed")
    root = brentq(
        lambda b: study.constrained_min(b)[0] - study.limit, 0, 0.001, xtol=1e-15
    )
    require(0.00065820 < root < 0.00065821, "different leakage threshold")
    print(
        f"ladder boundary {study.limit:.12f}; nonnegative minimum {floor:.12f}; critical screened leakage {root:.12f} mag"
    )
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(
        [
            "host",
            "screened",
            "weight",
            "fixed_gls_mag",
            "lower_mag",
            "upper_mag",
            "nonnegative_min_mag",
        ]
    )
    for i, host in enumerate(study.hosts):
        data = [weights[i], *(a[i] for a in shifts), positive[i]]
        writer.writerow(
            [
                host,
                int(i in study.screened),
                *[f"{x if abs(x) > 1e-12 else 0.0:.10f}" for x in data],
            ]
        )
    return scores, output.getvalue()


def native(plumb, work, scores, replay):
    cw.checked(HERE / "plumb.lock", LOCK)

    def run(*args):
        p = subprocess.run(
            [plumb, "--offline", *args],
            cwd=HERE,
            text=True,
            capture_output=True,
            timeout=240,
        )
        if p.returncode:
            raise RuntimeError(p.stderr or p.stdout[-1400:])

    run("lock", "--check", ".")
    run("validate", ".")
    other = {}
    for name in ("claims", "lower", "upper"):
        folder = work / name
        checks = name == "claims"
        target = "checks.plumb" if checks else "response.plumb"
        if replay:
            run("replay", folder, "--target", target)
        else:
            require(not folder.exists(), f"existing output for {name}")
            cmd = ["check", target] if checks else ["audit", target, "--case", name]
            run(*cmd, "--no-cache", "--locked", "--out", folder)
        receipt = c.read(folder / "receipt.json")
        env = receipt["envelope"]
        body = receipt["body"]
        require(
            env["target"] == target
            and env["compiler_sha256"] == c.digest(plumb)
            and env["workspace_lock_sha256"] == LOCK,
            "wrong replay inputs",
        )
        if checks:
            require(
                body["expectations"]
                == dict.fromkeys(
                    (
                        "upper_clears",
                        "lower_fails",
                        "outside_budget",
                        "calibrated_boundary",
                    ),
                    True,
                ),
                "missing contrast checks",
            )
            continue
        summary = body["audit_summary"]
        low = name == "lower"
        require(
            summary["experiment"]
            == dict(name=name, theory="response", free_parameters=[])
            and summary["tested_domain"]["fixed"]
            == {**c.FIXED, "eta": "-0.95" if low else "0.95"},
            "wrong background",
        )
        require(
            summary["status"] == ("contradicted" if low else "accommodation")
            and summary["coverage"] == "complete",
            "wrong audit status",
        )
        findings = body["findings"]
        require(
            body["scope_id"] == c.LABELS["primary"] and len(findings) == 9,
            "wrong scope",
        )
        for key, f in findings.items():
            label = key.split("::")[-1]
            kind = f["disposition"]["outcome"]["outcome"]
            failed = low and label in ("ladder", "global_joint")
            require(kind == ("conflict" if failed else "compared"), f"wrong {key}")
            measures = f["measures"]
            if label == "ladder":
                value = float(F(measures["chi2"]["hi"]))
                require(abs(value - scores[name]) < 1e-8, "wrong ladder score")
            elif label != "global_joint":
                value = {k: v for k, v in measures.items() if k.startswith("chi2")}
                require(
                    value and value == other.setdefault(key, value),
                    f"changed {key} score",
                )
        print(name, summary["status"], env["body_sha256"])
    require(len(other) == 7, "missing fixed controls")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", required=True, type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    scores, report = evaluate(build(args.r22, args.pp))
    require((HERE / "responses.csv").read_text() == report, "different host responses")
    native(args.plumb.resolve(), args.work.resolve(), scores, args.replay)


if __name__ == "__main__":
    main()
