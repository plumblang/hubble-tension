"""How much independent supernova information could expose a specified host step?"""

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path
import shutil
from string import Template

from astropy.io import fits
import numpy as np
from scipy.linalg import block_diag, cholesky, solve_triangular
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri

from dual import integral
from power_bounds import normal
from projection import HERE, TARGET, inputs
from run import DEFAULT_SOURCE, execute, receipt, use_data
from study import interval

STEP = "potential_0_4"
EXTRA = {
    "M101": 1,
    "N1365": 13,
    "N1448": 2,
    "N3447": 2,
    "N3972": 4,
    "N4424": 2,
    "N4536": 1,
    "N4639": 5,
    "N7329": 1,
}
LIMIT = ndtri(0.995) + ndtri(0.90)


def experiments(data):
    _, x, cov, names, controls, _, selections = data
    stars = np.ones(len(x))
    stars[selections[STEP]] = 0
    labels = sorted(set(names))
    active = np.array([label not in controls[STEP] for label in labels], dtype=float)
    np.testing.assert_array_equal(x[:2150, :37] @ active, stars[:2150])
    supernovae = np.arange(3130, 3207)
    outside = np.setdiff1d(np.arange(len(x)), supernovae)
    np.testing.assert_array_equal(cov[np.ix_(outside, supernovae)], 0)
    np.testing.assert_array_equal(x[outside, 42], 0)
    np.testing.assert_array_equal(x[outside, :37] @ active, stars[outside])
    # A new row uses the same host and absolute magnitude columns.
    rows = np.eye(46)[:37] + np.eye(46)[42]
    hosts = x[supernovae, :37]
    np.testing.assert_array_equal(hosts.sum(axis=1), 1)
    np.testing.assert_array_equal(rows[hosts.argmax(axis=1)], x[supernovae])
    if set(hosts.argmax(axis=1)) != set(range(37)):
        raise ValueError("uncovered host")
    extra = np.repeat(rows, [EXTRA.get(label, 0) for label in labels], axis=0)
    if len(extra) != 31:
        raise ValueError("unexpected design size")
    # Multipliers 10 and 100 make both added covariance blocks exact in FITS.
    related = np.vstack(
        [extra, rows[labels.index("M101")], rows[labels.index("N7329")]]
    )
    same = related[:, :37] @ related[:, :37].T
    return {
        "existing": (stars, x, cov),
        "perfect_cepheids": (
            hosts @ active,
            np.ones((77, 1)),
            cov[np.ix_(supernovae, supernovae)],
        ),
        "additional": (
            np.r_[stars, np.zeros(31)],
            np.vstack((x, 10 * extra)),
            block_diag(cov, np.eye(31)),
        ),
        "host_dependence": (
            np.r_[stars, np.zeros(33)],
            np.vstack((x, 100 * related)),
            block_diag(cov, 99 * np.eye(33) + same),
        ),
    }, rows


def prepare(study, work, trials):
    work.mkdir(parents=True)
    for name in ("ladder.plumb", "field.plumb"):
        shutil.copyfile(study / name, work / name)
    folder = work / "data"
    folder.mkdir()
    for name in ("proxies.json", "proxies.csv"):
        shutil.copyfile(study / "data" / name, folder / name)
    params = json.loads((study / "data/cal_params.json").read_bytes())["items"]
    axes = json.loads((study / "data/cal_rows.json").read_bytes())["items"]
    template = Template((HERE / "design.plumb.in").read_text())
    for key, (signal, x, cov) in trials.items():
        labels = axes.copy()
        columns = params
        if key == "perfect_cepheids":
            columns = [params[42]]
            labels = axes[3130:3207]
        elif key in {"additional", "host_dependence"}:
            for i, row in enumerate(x[3215:]):
                label = f"synthetic_{i:02d}_host_{np.argmax(row[:37]):02d}"
                labels.append(dict(axes[0], id=label))
        for suffix, items in [("index", labels), ("columns", columns)]:
            axis = f"{key}_{suffix}"
            doc = dict(schema_version="plumb.axis_manifest/v1", id=axis, items=items)
            (folder / f"{axis}.json").write_text(
                json.dumps(doc, separators=(",", ":")) + "\n"
            )
        for letter, arr in [("s", signal), ("x", x.T), ("v", cov)]:
            image = arr.astype(">f4")
            np.testing.assert_array_equal(image, arr)
            fits.writeto(folder / f"{key}_{letter}.fits", image)
        text = template.substitute(
            mask=key,
            noise={
                "existing": "No extra data are used.",
                "perfect_cepheids": "Allow one common intercept on the supernova equations after absorbing all stellar shifts into host distances.",
                "additional": "An extra standardized supernova independently constrains its host modulus plus M_B with sigma 0.1 mag.",
                "host_dependence": "Each new supernova has sigma 0.1 mag on host modulus plus M_B. New events in one host have pairwise correlation 0.01. New events in different hosts are independent and new events are independent of all original rows.",
            }[key],
            n=len(signal),
            columns=x.shape[1],
            budget=488,
            expected="conflict certified_enclosure"
            if key in {"additional", "host_dependence"}
            else "compared",
        )
        (work / f"{key}.plumb").write_text(text)


def numerical(trials):
    answers = {}
    for key, (s, x, v) in trials.items():
        lower = cholesky(v, lower=True)
        a = solve_triangular(lower, x, lower=True)
        b = solve_triangular(lower, s, lower=True)
        q, _, rank, _ = np.linalg.lstsq(a, b, rcond=None)
        if rank != x.shape[1]:
            raise ValueError("rank deficient")
        residual = b - a @ q
        answers[key] = (q[42] if len(q) > 1 else q[0], residual @ residual)
    return answers


def propose(original, channels, n, rho=0):
    """Propose a nuisance vector for an upper bound valid at every allocation."""
    s, x, v = original
    lower = cholesky(v, lower=True)
    a = solve_triangular(lower, x, lower=True)
    z = solve_triangular(lower, s, lower=True)
    normal_matrix = a.T @ a
    rhs = a.T @ z

    def nuisance(weights):
        counts = weights / (1 + rho * (weights - 1))
        return np.linalg.solve(
            normal_matrix + 100 * channels.T @ (channels * counts[:, None]), rhs
        )

    def cost(weights):
        beta = nuisance(weights)
        diff = z - a @ beta
        grad = 100 * (channels @ beta) ** 2
        scale = 1 + rho * (weights - 1)
        return -(diff @ diff + (weights / scale) @ grad), -grad * (1 - rho) / scale**2

    # Optimize in approximate magnitudes to keep numerical scales modest.
    def scaled(weights):
        score, grad = cost(weights)
        return score * 0.03, grad * 0.03

    opt = minimize(
        scaled,
        np.full(37, n / 37),
        jac=True,
        method="SLSQP",
        constraints=[
            dict(type="eq", fun=lambda w: w.sum() - n, jac=lambda w: np.ones_like(w))
        ],
        bounds=[(0, n)] * 37,
        options={"ftol": 1e-12, "maxiter": 500},
    )
    beta = nuisance(opt.x)
    u = solve_triangular(lower.T, z - a @ beta)
    return beta, u


def upper_bound(original, beta, precision_residual, n, floor, rho=F(0)):
    """Bound Q(s-X beta) and the most informative n future rows with integer products."""
    s, x, v = original
    if (
        n < 0
        or floor <= 0
        or not np.isin(s, (0, 1)).all()
        or not (isinstance(rho, F) and 0 <= rho < 1)
    ):
        raise ValueError("invalid design certificate inputs")
    for array in (x, v):
        np.testing.assert_array_equal(array.astype(np.float32), array)
    b = integral(beta, 96)
    u = integral(precision_residual, 96)
    scale = 1 << (149 + 96)
    centre, error = 0, 0
    for i, row in enumerate(v):
        r = int(s[i]) * scale - sum(
            a * c for a, c in zip(integral(x[i], 149), b, strict=True)
        )
        vu = sum(a * c for a, c in zip(integral(row, 149), u, strict=True))
        centre += u[i] * (2 * r - vu)
        power = -((math.frexp(float(row[i]))[1] - 1) // 2)
        error += ((r - vu) << max(0, power)) ** 2
    current = F(centre, scale << 96) + F(error, scale**2) / floor
    # A host with j equicorrelated observations carries j/(1+(j-1)rho)
    # independent observations' worth of information along its common mean.
    effective = [F(j) / (1 + (j - 1) * rho) for j in range(n + 1)]
    increments = [
        F(100 * (b[i] + b[42]) ** 2, 1 << 192) * (right - left)
        for i in range(37)
        for left, right in zip(effective, effective[1:])
    ]
    return current + sum(sorted(increments, reverse=True)[:n])


def guarantee(estimates, trials, channels, directory):
    bounds = {}
    for key, (effect, score) in estimates.items():
        result = receipt(directory, key)["projected"]["measures"]
        bounds[key] = (
            interval(result["qhat.M_B"], effect),
            interval(result["chi2_min"], score),
        )
        if key == "existing":
            floor = F(result["spd.m"])
    lo, hi = bounds["existing"][0]
    if not lo < hi < 0 or floor <= 0:
        raise ValueError("unverified response or covariance")
    amin, amax = F("0.1538965945") / (-lo), F("0.1538965946") / (-hi)
    # Check quantile brackets using the same rational integrals as the control test.
    for cut, prob in [("2.575829", "0.995"), ("1.281551", "0.90")]:
        if not normal(F(cut))[1] < F(prob) < normal(F(cut) + F("0.000001"))[0]:
            raise ValueError("uncertain Gaussian quantile")
    original = trials["existing"]
    beta, u = propose(original, channels, 30)
    upper = upper_bound(original, beta, u, 30, floor)
    if not (
        amax**2 * upper < F("3.85492") ** 2
        and normal(F("3.85492") - F("2.575829"))[1] < F("0.89957")
    ):
        raise ValueError("some 30-event designs remain unresolved")
    if not (
        amin**2 * bounds["additional"][1][0] > F("3.86522") ** 2
        and normal(F("3.86522") - F("2.575830"))[0] > F("0.90136")
    ):
        raise ValueError("the proposed allocation lacks sufficient separation")
    if not (
        amax**2 * bounds["perfect_cepheids"][1][1] < F("3.51349") ** 2
        and normal(F("3.51349") - F("2.575829"))[1] < F("0.8258")
    ):
        raise ValueError("Cepheid-only ceiling not verified")
    beta, u = propose(original, channels, 32, rho=0.01)
    related = upper_bound(original, beta, u, 32, floor, rho=F(1, 100))
    if not (
        amax**2 * related < F("3.85702") ** 2
        and normal(F("3.85702") - F("2.575829"))[1] < F("0.89994")
        and amin**2 * bounds["host_dependence"][1][0] > F("3.86552") ** 2
        and normal(F("3.86552") - F("2.575830"))[0] > F("0.90140")
    ):
        raise ValueError("within-host correlation sensitivity not established")
    amp = TARGET / -estimates["existing"][0]
    print(f"Step {amp:.9f} mag from effective weight {-estimates['existing'][0]:.9f}")
    for key, value in [
        *((k, v[1]) for k, v in estimates.items()),
        ("any_30_ceiling", float(upper)),
        ("related_32_ceiling", float(related)),
    ]:
        dist = amp * np.sqrt(value)
        print(f"{key:18} D={dist:.7f} power={ndtr(dist - ndtri(0.995)):.8f}")
    print(f"Verified maximum for 30 below {LIMIT:.8f} and witness for 31 above it.")
    print("At 1% correlation among new events in each host, the minimum is 33.")


def run(binary, source, directory, study, workspace, replay):
    use_data(source)
    if (study / "plumb.lock").read_bytes() != (HERE / "reviewed.lock").read_bytes():
        raise ValueError("unreviewed input study")
    execute(binary, study, "lock", "--check", ".")
    trials, channels = experiments(inputs(directory))
    lock = HERE / "design.lock"
    if not replay:
        prepare(study, workspace, trials)
        shutil.copyfile(lock, workspace / "plumb.lock")
    if (workspace / "plumb.lock").read_bytes() != lock.read_bytes():
        raise ValueError("unreviewed design")
    execute(binary, workspace, "lock", "--check", ".")
    execute(binary, workspace, "validate", ".")
    for key in ["field", *trials]:
        if replay:
            execute(
                binary, workspace, "replay", "runs/" + key, "--target", key + ".plumb"
            )
        else:
            execute(
                binary,
                workspace,
                "check",
                "--locked",
                key + ".plumb",
                "--out",
                "runs/" + key,
            )
        receipt(workspace, key)
    guarantee(numerical(trials), trials, channels, workspace)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("study", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the Plumb binary with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.study.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
