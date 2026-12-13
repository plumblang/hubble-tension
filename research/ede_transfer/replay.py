#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["camb==1.6.5", "cobaya==3.6.2", "sacc==2.4", "PyYAML==6.0.4", "numpy==2.5.5", "scipy==1.18.1", "astropy==8.0.3"]
# ///
"""Replay the matched points and the fixed synthetic recovery experiment offline."""

import argparse
import csv
import os
import tempfile
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"
os.environ["OMP_NUM_THREADS"] = "2"

import numpy as np  # noqa: E402

import cmb  # noqa: E402
import margins  # noqa: E402
import recovery as r  # noqa: E402
import solvers as s  # noqa: E402


def calibrated(tracers, lya=None):
    """Signed errors on the model prediction, with the Ly-alpha radial component first."""
    s.require(tuple(tracers) == tuple(t[0] for t in r.TRACERS), "missing or reordered tracers")
    s.require(lya is not None and len(lya) == 2 and np.isfinite(lya).all(), "Ly-alpha transfer missing")
    out = []
    for i, fit in enumerate(tracers.values()):
        ratio = fit.fitted / fit.truth
        out.extend([ratio[0]-1] if i == 0 else r.axes(*ratio)-1)
    return np.array([*out, *lya])


def chi2(predictions, obs, cov):
    residual = predictions - obs
    return residual @ np.linalg.solve(cov, residual)


def response(run, models, params, obs, cov, noise):
    fid = models["fid"]
    peaks = None if run == "sine" else r.extrema(fid, params["fid"])
    grid = r.Grid(fine=run in ("fine", "sine", "class_rec", "camb_fine"))
    fits = {}
    for i, tracer in enumerate(r.TRACERS):
        splits = {key: r.Split(m, params[key], i, fid, peaks) for key, m in models.items()}
        test = r.Experiment(grid, splits["fid"])
        for name, source in splits.items():
            modes = ("full", "wiggles", "response", "bias") if name == "ede" else ("full",)
            for mode in modes:
                truth, data = test.inject(source, mode)
                fit = test.fit(truth, data)
                if (run, name, mode) == ("base", "ede", "full"):
                    for axis, label in enumerate(("iso", "AP")[:test.n]):
                        print(tracer[0], label, "target", f"{truth[axis]:.7f}",
                              "fit", f"{fit.fitted[axis]:.7f}", "shift %", f"{100*fit.shift[axis]:.5f}")
                if name == "fid":
                    s.require(np.max(abs(fit.shift)) < 1e-5, "failed fiducial self-recovery")
                    wrong = r.Fit(truth/[1.01, 1], fit.fitted, fit.cost)
                    s.require(wrong.flagged(i == 0), "failed to detect a wrong ruler")
                fits.setdefault((name, mode), {})[tracer[0]] = fit
        if run == "base":
            noise.extend(r.paired_noise(test, splits["ede"]))

    for (name, mode), results in fits.items():
        delta = calibrated(results, lya=(0., 0.))
        flags = [t for t, f in results.items() if f.flagged(t == "BGS")]
        score = chi2(models[name].predictions()*(1+delta), obs, cov)
        yield (run, name, mode, "|".join(flags) or "-", *[f"{100*x:.6f}" for x in delta[:11]], score)


def physical_points(binary, tmp, params):
    refined = {}
    for run in margins.RUNS:
        if run == "sine":
            yield run, refined
            continue
        models = {}
        for key, p in params.items():
            if key == "off" and run not in ("base", "fine"):
                continue
            print(f"{run}  {key}", flush=True)
            if run in ("base", "fine"):
                model = s.class_linear(binary, p, tmp, fine=run == "fine")
            elif run == "class_rec":
                model = s.class_linear(binary, p, tmp, fine=True, recfast=refined[key].yhe)
            else:
                model = s.camb_linear(p, refined[key].yhe, fine=run == "camb_fine")
            models[key] = model
        if run == "fine":
            refined = models
        yield run, models


def experiment(binary, raw, tmp, inputs, params):
    case, rows, covariance, _, cut = inputs
    obs = np.array([float(row[2]) for row in rows])
    cov = np.array(covariance, dtype=float)
    replay, center, allowance = s.replay_ruler(binary, tmp)
    print(f"archived ruler {center:.6f} Mpc, replay {replay:.6f} Mpc")
    s.require(abs(replay-center) <= allowance, "outside archived ruler discrepancy")
    shifts = [margins.HEADER]
    noise = [("tracer", "covariance", "axis", "boundary_draws", "complete_pairs",
              "mean_difference_pct", "paired_mcse_pct", "scatter_pct")]
    linear = [("run", "point", "YHe", "z_drag", "rd_Mpc", "DESI", "in_receipt_interval")]
    fluid = [("run", "change", "z_drag", "rd_Mpc", "DESI")]
    for run, models in physical_points(binary, tmp, params):
        if run != "sine":
            for key, m in models.items():
                score = chi2(m.predictions(), obs, cov)
                inside = float(case.ends[0]) <= m.rd <= float(case.ends[1])
                linear.append((run, key, m.yhe, m.zd, m.rd, score, str(inside) if key == "ede" else "-"))
        if run in ("base", "fine"):
            m = models["ede"]
            for change, (z, rd) in (("scalar", (m.zd, m.rd)), ("swap_field", (m.zd, m.envelope)),
                                    ("proxy_at_scalar_drag", s.fluid(params["ede"], m.zd)),
                                    ("proxy", s.fluid(params["ede"]))):
                score = chi2(m.predictions(rd), obs, cov)
                fluid.append((run, change, z, rd, score))
                if change in ("scalar", "proxy"):
                    s.require((score <= cut) == (change == "scalar"), "conditional ruler check changed")
        shifts.extend(response(run, models, params, obs, cov, noise))
    print("CMB release and independent projections", flush=True)
    sky, separation = cmb.evaluate(raw, tmp, binary, params, obs, cov)
    return {"linear": linear, "fluid": fluid, "sky": sky, "separation": separation,
            "shifts": shifts, "noise": noise}


def save(tables, directory):
    for name, rows in tables.items():
        with (directory / (name+".csv")).open("x") as f:
            writer = csv.writer(f, lineterminator="\n")
            for row in rows:
                writer.writerow(f"{x:.7f}" if isinstance(x, (float, np.floating)) else x for x in row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--std", type=Path, default=s.ROOT.parent / "plumb/std")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--class-ede", type=Path, help="binary matching the stored point receipt")
    mode.add_argument("--build", action="store_true", help="build from the pinned source in RAW")
    output = parser.add_mutually_exclusive_group(required=True)
    output.add_argument("--check", action="store_true", help="compare printed tables byte for byte")
    output.add_argument("--out", type=Path, help="new directory for separate results")
    parser.add_argument("--coupling", action="store_true",
                        help="run just the separate quadratic mode-coupling injection")
    args = parser.parse_args()
    import camb
    import spectral_point as release

    raw = args.raw.resolve()
    inputs = s.pinned_inputs(raw, args.std)
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder).resolve()
        if args.build:
            s.require((raw / release.CLASS_SOURCES[s.NAME][1]).is_file(), "missing source archive")
            binary = release.build_class(raw, tmp, s.NAME)
        else:
            binary = args.class_ede.resolve()
        params = s.settings(raw, binary, rebuilt=args.build)
        print("CLASS_EDE", release.digest(binary))
        print("CAMB", camb.__version__, release.digest(Path(camb.baseconfig.camblib._name)))
        if args.coupling:
            import coupling

            models = {k: s.class_linear(binary, params[k], tmp, fine=True) for k in ("fid", "ede")}
            tables = {"coupling": list(coupling.experiment(models, params))}
        else:
            tables = experiment(binary, raw, tmp, inputs, params)
        s.require(all(np.isfinite(v) for rows in tables.values() for row in rows for v in row
                      if isinstance(v, (float, np.floating))), "non-finite output")
        directory = tmp / "tables" if args.check else args.out
        directory.mkdir()
        save(tables, directory)
        if args.check:
            for name in tables:
                path = name + ".csv"
                s.require((directory / path).read_bytes() == (s.HERE / path).read_bytes(),
                          f"{path} differs. Use --out for comparison")
            print("Reproduced", ", ".join(tables))


if __name__ == "__main__":
    main()
