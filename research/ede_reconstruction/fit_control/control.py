"""Range, broadband and empirical-covariance sensitivity for retained multipoles."""

import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
sys.path.insert(0, str(PARENT))
import recon_probe as probe  # noqa: E402
import volumes  # noqa: E402


RANGES = {"wide": (62, 150), "trim": (66, 146), "core": (70, 142)}
CASES = {
    "pilot": slice(0, 12),
    "matched": slice(12, 120),
    "expanded": slice(12, 1092),
    "new": slice(120, 1092),
}
METHODS = ("raw", "cv")
PHASES = ("pre", "post")


def get_arrays():
    return volumes.read_archive(PARENT / "data/volume/xi.npz")


def template(index):
    probe.TRACER_INDEX = index
    fid = probe.load("fid")
    peaks = probe.rec.extrema(fid, probe.FID_PARAMS)
    split = probe.rec.Split(fid, probe.FID_PARAMS, index, fid, peaks)
    test = probe.rec.Experiment(probe.rec.Grid(), split)
    ede = probe.load("ede")
    geom = (ede.dm[index] / fid.dm[index], ede.dh[index] / fid.dh[index])
    truth = probe.rec.dilations(*geom) * [fid.rd / ede.rd, 1]
    if index == 0:
        truth[1] = 1
    return test, truth


def selected(index, fit_range):
    lo, hi = RANGES[fit_range]
    centers = probe.rec.S
    one = np.flatnonzero((centers >= lo) & (centers <= hi))
    return np.concatenate(
        [one + k * len(centers) for k in range(1 if index == 0 else 2)]
    )


def empirical_covariance(arrays, method, index, phase, rows):
    # Full phase set is fixed for all nested sample sizes. A diagonal shrinkage
    # keeps the 120-phase, 46-bin matrices from following chance correlations.
    x = arrays[f"{method}_{index}_fid_{phase}"][:, rows]
    c = np.cov(x, rowvar=False)
    fraction = 0.5 if index != 5 else 0.25
    c = (1 - fraction) * c + fraction * np.diag(np.diag(c))
    return np.linalg.cholesky(c)


class Profile:
    def __init__(self, experiment, rows, chol, nphase):
        self.exp, self.rows, self.chol, self.nphase = experiment, rows, chol, nphase
        self.npoles = experiment.n
        self.centers = np.tile(probe.rec.S, self.npoles)[rows]
        self.pole = np.repeat(np.arange(self.npoles), len(probe.rec.S))[rows]
        self.smooth = self._smooth()

    def _smooth(self):
        e, g = self.exp, self.exp.grid
        k, mu = g.k, g.mu
        pk = (
            e.template.nw(k)
            * ((e.bias + e.growth * mu**2) / (1 + 0.5 * (2 * k * mu) ** 2)) ** 2
        )
        return g.transform(pk, e.n)[self.rows]

    def vector(self, iso, ap):
        e = self.exp
        return e.template_vector(iso, ap, e.bias, 1, 2, 3, e.parallel)[self.rows]

    def design(self, signal):
        # An independent BAO-style broadband: a separate amplitude and
        # A_ell(s)=c0+c1/s+c2/s^2 for each retained multipole.
        cols = []
        for pole in range(self.npoles):
            mask = (self.pole == pole).astype(float)
            for shape in (
                signal,
                np.ones_like(signal),
                100 / self.centers,
                (100 / self.centers) ** 2,
            ):
                cols.append(mask * shape)
        return np.column_stack(cols)

    def cost(self, data, signal):
        design = solve_triangular(self.chol, self.design(signal), lower=True)
        target = solve_triangular(self.chol, data[self.rows], lower=True)
        scale = np.linalg.norm(design, axis=0)
        if np.any(scale == 0):
            raise ValueError("unidentifiable profile column")
        coeff, _, rank, _ = np.linalg.lstsq(design / scale, target, rcond=1e-10)
        if rank != design.shape[1]:
            raise ValueError("unidentifiable broadband")
        residual = target - (design / scale) @ coeff
        return float(residual @ residual), coeff / scale

    def fit(self, data):
        bounds = ((0.85, 1.15),) if self.npoles == 1 else ((0.85, 1.15), (0.8, 1.2))

        def loss(x):
            return self.cost(data, self.vector(x[0], x[1] if self.npoles == 2 else 1))[
                0
            ]

        starts = (
            ((1.0,), (0.97,), (1.03,))
            if self.npoles == 1
            else ((1.0, 1.0), (0.97, 1.0), (1.03, 1.0), (1.0, 0.95), (1.0, 1.05))
        )
        fits = [
            minimize(
                loss,
                start,
                method="L-BFGS-B",
                bounds=bounds,
                options={"ftol": 1e-12, "gtol": 1e-9, "maxiter": 200},
            )
            for start in starts
        ]
        best = min(fits, key=lambda fit: fit.fun)
        if not best.success and np.linalg.norm(best.jac, ord=np.inf) > 1e-5:
            return None, "optimizer failed", None
        if any(
            abs(value - edge) < 0.005
            for value, (low, high) in zip(best.x, bounds)
            for edge in (low, high)
        ):
            return None, "dilation at or near prior boundary", None
        iso = float(best.x[0])
        ap = float(best.x[1]) if self.npoles == 2 else 1.0
        _, coefficients = self.cost(data, self.vector(iso, ap))
        if any(coefficients[4 * pole] <= 0 for pole in range(self.npoles)):
            return None, "nonpositive BAO amplitude", None
        smooth_cost, _ = self.cost(data, self.smooth)
        evidence = self.nphase * (smooth_cost - best.fun)
        return np.array([iso, ap]), "", evidence


def response(fid_fit, ede_fit, truth):
    q = (ede_fit / truth) / fid_fit
    iso, ap = q
    return 100 * np.array(
        [iso - 1, ap - 1, iso * ap ** (-1 / 3) - 1, iso * ap ** (2 / 3) - 1]
    )


def evaluate(arrays, method, index, phase, fit_range, case):
    experiment, truth = template(index)
    rows = selected(index, fit_range)
    chol = empirical_covariance(arrays, method, index, phase, rows)
    ids = CASES[case]
    if index != 5 and case in ("expanded", "new"):
        raise ValueError("the non-QSO phases are only available through 119")
    nphase = len(range(*ids.indices(arrays[f"{method}_{index}_fid_{phase}"].shape[0])))
    profile = Profile(experiment, rows, chol, nphase)
    fits = []
    reasons = []
    evidence = []
    for name in ("fid", "ede"):
        x = arrays[f"{method}_{index}_{name}_{phase}"][ids].mean(axis=0)
        fitted, reason, delta = profile.fit(x)
        fits.append(fitted)
        reasons.append(reason)
        evidence.append(delta)
    values = response(*fits, truth) if all(fit is not None for fit in fits) else None
    return values, reasons, evidence, fits


def controls(arrays):
    records = []
    for method, index, case in (
        ("cv", 5, "pilot"),
        ("cv", 5, "expanded"),
        ("raw", 5, "expanded"),
        ("cv", 3, "matched"),
    ):
        phase, fit_range = "post", "wide"
        experiment, _ = template(index)
        rows = selected(index, fit_range)
        chol = empirical_covariance(arrays, method, index, phase, rows)
        data = arrays[f"{method}_{index}_fid_{phase}"][CASES[case]].mean(axis=0)
        nphase = len(arrays[f"{method}_{index}_fid_{phase}"][CASES[case]])
        profile = Profile(experiment, rows, chol, nphase)
        baseline, base_reason, _ = profile.fit(data)
        injection = np.zeros_like(data)
        injection[rows] = profile.vector(1.01, 0.995) - profile.vector(1, 1)
        shifted, shifted_reason, _ = profile.fit(data + injection)
        no_wiggle = np.zeros_like(data)
        no_wiggle[rows] = profile.vector(1, 1) - profile.smooth
        null, null_reason, null_evidence = profile.fit(data - no_wiggle)
        records.append(
            dict(
                method=method,
                case=case,
                tracer=probe.rec.TRACERS[index][0],
                injected_iso_pct=1.0,
                injected_ap_pct=-0.5,
                recovered_iso_pp=""
                if baseline is None or shifted is None
                else f"{100 * (shifted[0] - baseline[0]):.6f}",
                recovered_ap_pp=""
                if baseline is None or shifted is None
                else f"{100 * (shifted[1] - baseline[1]):.6f}",
                injection_refusal=" | ".join(
                    x for x in (base_reason, shifted_reason) if x
                ),
                no_wiggle_refusal=null_reason,
                no_wiggle_evidence=""
                if null_evidence is None
                else f"{null_evidence:.3f}",
            )
        )
    return records


def write_rows(path, records):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=tuple(records[0]), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(records)


def deletion_checks(arrays):
    # Refit means after deleting phase groups. These are sampling diagnostics
    # for synthetic boxes, not calibrated observational uncertainties.
    designs = (
        (3, "pilot", "wide", 12, 1),
        (3, "matched", "wide", 9, 12),
        (5, "pilot", "wide", 12, 1),
        (5, "expanded", "wide", 10, 108),
        (5, "expanded", "trim", 10, 108),
        (5, "new", "wide", 9, 108),
        (5, "new", "trim", 9, 108),
    )
    records = []
    for index, case, fit_range, groups, group_size in designs:
        experiment, truth = template(index)
        size = arrays[f"cv_{index}_fid_post"].shape[0]
        ids = np.arange(*CASES[case].indices(size))
        rows = selected(index, fit_range)
        chol = empirical_covariance(arrays, "cv", index, "post", rows)
        profile = Profile(experiment, rows, chol, len(ids))

        def fit_subset(indices):
            fitted = []
            for name in ("fid", "ede"):
                mean = arrays[f"cv_{index}_{name}_post"][indices].mean(axis=0)
                result, _, _ = profile.fit(mean)
                fitted.append(result)
            return None if any(x is None for x in fitted) else response(*fitted, truth)

        point = fit_subset(ids)
        replicas = []
        for j in range(groups):
            keep = np.r_[ids[: j * group_size], ids[(j + 1) * group_size :]]
            replicas.append(fit_subset(keep))
        valid = [x for x in replicas if x is not None]
        error = None
        if point is not None and len(valid) == groups:
            data = np.asarray(valid)
            error = np.sqrt(
                (groups - 1) / groups * np.sum((data - data.mean(axis=0)) ** 2, axis=0)
            )
        for k, metric in enumerate(("iso", "ap", "m", "h")):
            records.append(
                dict(
                    method="cv",
                    tracer=probe.rec.TRACERS[index][0],
                    case=case,
                    range=fit_range,
                    metric=metric,
                    point_pct="" if point is None else f"{point[k]:.6f}",
                    deletions=groups,
                    failed=groups - len(valid),
                    se_pp="" if error is None else f"{error[k]:.6f}",
                )
            )
    return records


def run(path):
    arrays = get_arrays()
    records = []
    for method in METHODS:
        for index, name in enumerate(probe.rec.TRACERS):
            for case in (
                ("pilot", "matched", "expanded", "new")
                if index == 5
                else ("pilot", "matched")
            ):
                for phase in PHASES:
                    for fit_range in RANGES:
                        values, reasons, evidence, fits = evaluate(
                            arrays, method, index, phase, fit_range, case
                        )
                        records.append(
                            dict(
                                method=method,
                                case=case,
                                tracer=name[0],
                                phase=phase,
                                range=fit_range,
                                refusal=" | ".join(x for x in reasons if x),
                                iso_pct="" if values is None else f"{values[0]:.6f}",
                                ap_pct=""
                                if values is None or index == 0
                                else f"{values[1]:.6f}",
                                m_pct=""
                                if values is None or index == 0
                                else f"{values[2]:.6f}",
                                h_pct=""
                                if values is None or index == 0
                                else f"{values[3]:.6f}",
                                fid_evidence=""
                                if evidence[0] is None
                                else f"{evidence[0]:.3f}",
                                ede_evidence=""
                                if evidence[1] is None
                                else f"{evidence[1]:.3f}",
                            )
                        )
    write_rows(path, records)
    write_rows(path.with_name("controls.csv"), controls(arrays))
    write_rows(path.with_name("deletions.csv"), deletion_checks(arrays))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE / "results.csv")
    run(parser.parse_args().out)
