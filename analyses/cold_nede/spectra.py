#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["camb==1.6.5", "cobaya==3.6.2", "sacc==2.4", "PyYAML==6.0.4", "numpy==2.5.5", "scipy==1.18.1", "astropy==8.0.3"]
# ///
"""Recompute the archived TriggerCLASS point and check the ACT window sums."""

import argparse
import csv
from decimal import Decimal
from fractions import Fraction
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

import numpy as np

from reference import REVISION, archived_point, solver_settings

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from spectral_point import cmb_likelihoods, digest, lcdm_inputs, release
from triage import read_json


SOURCE_SHA = "3c4111cb46359999f71e44005d1ba2765c2db4cf46f7fe2e87c84b469665c690"
PROFILES = ("base", "lens", "fine", "wide", "linear", "halofit")
SIMPLE_CAL = (1.0041, 1.0008)
POINT_FINDINGS = {"recfast_base": "cold_recfast", "full_base": "cold_full",
                  "simple_internal": "simple_internal", "simple_direct": "simple_direct",
                  "lcdm_recfast": "lcdm_recfast", "lcdm_full": "lcdm_full"}
COLUMNS = {"tt": 1, "te": 4, "ee": 2}


def build(cache, work, full, direct):
    archive = release(cache, "https://codeload.github.com/",
                      "NEDE-Cosmo/TriggerCLASS/tar.gz/" + REVISION, SOURCE_SHA)
    work = work / f"solver_{int(full)}{int(direct)}"
    work.mkdir()
    with tarfile.open(archive) as tar:
        tar.extractall(work, filter="data")
    root = work / ("TriggerCLASS-" + REVISION)
    if direct:
        subprocess.run(["git", "apply", "--no-index", "--unidiff-zero", HERE / "trigger_background.patch"],
                       cwd=root, check=True)
    header = root / "hyrec/history.h"
    text = header.read_text()
    if text.count("#define MODEL RECFAST") != 1:
        raise ValueError("unexpected bundled hydrogen model")
    if full:
        header.write_text(text.replace("#define MODEL RECFAST", "#define MODEL FULL"))
    linker = "-fPIC -Wl,-S" if sys.platform == "darwin" else "-fPIC"
    subprocess.run(["make", "-j2", "MDIR=.", "CC=" + os.environ.get("CC", "gcc"),
                    "OPTFLAG=-O2 -std=gnu17", "LDFLAG=" + linker, "class"],
                   cwd=root, check=True, stdout=sys.stderr)
    print("TriggerCLASS", REVISION, f"full={full} direct={direct}", "sha256", digest(root / "class"), flush=True)
    return root


def settings_for_witness(root):
    point = archived_point(root)
    witness = read_json(HERE / "witness.json")
    coords = {"little_h": "h", "b": "omega_b", "f_nede": "frac_EDE", "log_mass": "log10mass"}
    for key, name in coords.items():
        if Decimal(witness[key]) != Decimal(str(point[name])):
            raise ValueError(f"{key} differs from runNEDE_base_wH0.bestfit")
    if Decimal(witness["bc"]) - Decimal(witness["b"]) != Decimal(str(point["omega_cdm"])):
        raise ValueError("omega_cdm differs from runNEDE_base_wH0.bestfit")
    settings = solver_settings(root, point)
    if settings["Junction_tag"] != 1 or "recombination" in settings or "non linear" in settings:
        raise ValueError("unexpected archived physics settings")
    settings.update({"output": "tCl,pCl,lCl,mPk", "format": "camb", "lensing": "yes",
                     "l_max_scalars": 9000, "write parameters": "yes", "perturbations_verbose": 1})
    return settings


def control_settings(settings, lcdm):
    # Same 0.06 eV thermal species as TriggerCLASS, 1.0132 of total N_eff.
    drop = {"ln10^{10}A_s", "sBBN file", "Bubble_trigger_H_over_m", "EDE2_clock_ini",
            "EDE2_clock_mass", "Omega_EDE2", "three_cvis2_EDE", "three_eos_EDE",
            "three_ceff2_EDE", "Junction_tag"}
    result = {k: v for k, v in settings.items() if k not in drop}
    result.update(h=Decimal(lcdm["H0"]) / 100, omega_b=lcdm["ombh2"], omega_cdm=lcdm["omch2"],
                  n_s=lcdm["ns"], tau_reio=lcdm["tau"], A_s=lcdm["As"], YHe=lcdm["YHe"],
                  N_ur=Decimal(lcdm["nnu"]) - Decimal("1.0132"))
    return result


def profile_overrides(root, profile):
    if profile == "linear":
        return {}
    if profile == "halofit":
        return {"non linear": "halofit"}
    result = {"non linear": "hmcode"}
    if profile in ("lens", "fine"):
        for line in (root / "cl_permille.pre").read_text().splitlines():
            if line.strip() and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                result[key.strip()] = value.strip()
        result["accurate_lensing"] = 1
        if profile == "fine":
            result.update(l_linstep=20, l_logstep=1.06, k_step_sub=.035, l_max_scalars=11050)
    elif profile == "wide":
        result["P_k_max_h/Mpc"] = 100.
    elif profile != "base":
        raise ValueError(profile)
    return result


def read_lensed(path, lmax):
    rows = []
    header = "# 1:l 2:TT 3:EE 4:BB 5:TE 6:dd 7:dT 8:dE"
    found = False
    for line in path.read_text().splitlines():
        if line.startswith("#"):
            found |= " ".join(line.split()) == header
        elif line.strip():
            cols = line.split()
            if len(cols) != 8 or int(cols[0]) != len(rows) + 2:
                raise ValueError(f"unexpected multipole or column count: {line}")
            rows.append(cols)
    if not found or len(rows) != lmax - 1:
        raise ValueError("incomplete or mislabelled CAMB-format lensed output")
    cl = {pol: np.pad(np.array([row[col] for row in rows], dtype=float), (2, 0))
          for pol, col in COLUMNS.items()}
    if not all(np.isfinite(v).all() for v in cl.values()):
        raise ValueError("nonfinite spectrum")
    return rows, cl


def solve(root, work, name, settings):
    run = work / name
    run.mkdir()
    ini = run / "input.ini"
    args = {**settings, "root": run / "nede_"}
    ini.write_text("".join(f"{key} = {value}\n" for key, value in args.items()))
    proc = subprocess.run([root / "class", ini], cwd=root, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if proc.returncode:
        raise RuntimeError(proc.stdout)
    unused = (run / "nede_unused_parameters").read_text().splitlines()
    if any(line.strip() and not line.startswith("#") for line in unused):
        raise ValueError(f"{name} has unused inputs: {unused}")
    for line in proc.stdout.splitlines():
        if "WARNING" in line or "comoving sound horizon rs =" in line or "internal HyRec H" in line:
            print(name, line.strip(), flush=True)
    return read_lensed(run / "nede_cl_lensed.dat", args["l_max_scalars"]), digest(run / "nede_background.dat")


def bandpowers(act, rows):
    # Apply the production FITS windows to the printed decimal spectra.
    bands = {}
    for meta in act.spec_meta:
        pol, window = meta["pol"], meta["window"]
        for n, (idx, weights) in enumerate(zip(meta["idx"], window.weight.T, strict=True)):
            if idx != len(bands) or n >= 45:
                raise ValueError("unexpected ACT ordering")
            value = Decimal(0)
            for k in np.flatnonzero(weights):
                ell = int(window.values[k])
                if not 576 <= ell <= 6325 or window.values[k] != ell:
                    raise ValueError("unexpected ACT window support")
                value += Decimal(rows[ell - 2][COLUMNS[pol]]) * Decimal(str(weights[k]))
            bands[f"{pol}{n:02d}"] = value
    expected = [f"{pol}{n:02d}" for pol in COLUMNS for n in range(45)]
    if list(bands) != expected:
        raise ValueError("missing or reordered ACT bands")
    return bands


def verify_column(act, name, rows, cl, calibration):
    values = bandpowers(act, rows)
    with (HERE / "trigger_act.csv").open() as stream:
        table = csv.DictReader(stream)
        columns = ["id", *(m + "_" + p for m in ("recfast", "full") for p in PROFILES),
                   "simple_internal", "simple_direct", "full_internal", "lcdm_recfast", "lcdm_full"]
        if table.fieldnames != columns:
            raise ValueError(f"unexpected band columns: {table.fieldnames}")
        for (label, value), saved in zip(values.items(), table, strict=True):
            if None in saved or saved["id"] != label or Decimal(saved[name]) != value:
                raise ValueError(f"{name} {label}: got {value}, saved {saved}")
    a, p = calibration
    score = act.chi_square(cl, a, p) + ((a - 1) / .003)**2
    if not np.isfinite(score):
        raise ValueError(f"{name}: nonfinite release score")
    if name in POINT_FINDINGS:
        receipt = read_json(HERE / "controls/trigger_act/receipt.json")
        measures = receipt["body"]["findings"][POINT_FINDINGS[name]]["measures"]
        if not Fraction(measures["chi2"]["lo"]) <= score <= Fraction(measures["chi2"]["hi"]):
            raise ValueError(f"{name}: release score {score} outside the receipt")
    print(name, f"135 bands match, ACT at A={a}, P={p} with prior {score:.8f}, "
          f"at unit calibration {act.chi_square(cl, 1., 1.):.8f}", flush=True)


def junction_controls(root, work, settings, act, plik):
    refined = {"back_integration_stepsize": .0025, "decay_res_enhancement": 200}
    for tag, overrides in (("original", {}), ("refined", refined)):
        background = set()
        for junction in (1, 0):
            name = f"junction_{junction}_{tag}"
            (_, cl), bg = solve(root, work, name, {**settings, **overrides, "Junction_tag": junction})
            background.add(bg)
            print(name, f"ACT {act.chi_square(cl, 1., 1.):.6f}, "
                  f"Plik-lite {plik.get_chi_squared(0, cl['tt'], cl['te'], cl['ee'], 1.):.6f}", flush=True)
        if len(background) != 1:
            raise ValueError("junction control changed the background")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True, help="directory for hash-checked upstream inputs")
    parser.add_argument("--profiles", nargs="+", choices=PROFILES, default=["base"],
                        help="matched profiles to replay (fine needs substantial RAM)")
    parser.add_argument("--junction", action="store_true", help="also switch perturbation matching off and on")
    args = parser.parse_args()
    cache = args.cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    lcdm = lcdm_inputs(cache)
    lcdm_cal = float(lcdm["A_planck"]), float(lcdm["P_act"])
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        act, plik, _, _ = cmb_likelihoods(cache, work)
        stock = build(cache, work, full=False, direct=False)
        corrected = build(cache, work, full=True, direct=True)
        for profile in args.profiles:
            backgrounds = set()
            for model, root, flags in (("recfast", stock, {}), ("full", corrected, {"recombination": "HyRec"})):
                pair = {**settings_for_witness(root), **profile_overrides(root, profile), **flags}
                name = model + "_" + profile
                (rows, cl), bg = solve(root, work, name, pair)
                backgrounds.add(bg)
                verify_column(act, name, rows, cl, lcdm_cal)
                if profile == "base":
                    name = "lcdm_" + model
                    (rows, cl), _ = solve(root, work, name, control_settings(pair, lcdm))
                    verify_column(act, name, rows, cl, lcdm_cal)

            # Isolate the two choices in the old HyRec interface. Its stock
            # hydrogen switch selects RECFAST, and its own H(z) omits NEDE.
            if profile == "base":
                for name, root in (("simple_internal", stock),
                                   ("simple_direct", build(cache, work, full=False, direct=True)),
                                   ("full_internal", build(cache, work, full=True, direct=False))):
                    settings = {**settings_for_witness(root), **profile_overrides(root, profile),
                                "recombination": "HyRec"}
                    (rows, cl), bg = solve(root, work, name, settings)
                    backgrounds.add(bg)
                    cal = SIMPLE_CAL if name.startswith("simple_") else lcdm_cal
                    verify_column(act, name, rows, cl, cal)
            if len(backgrounds) != 1:
                raise ValueError(f"{profile}: the background changed between treatments")
        if args.junction:
            junction_controls(stock, work, settings_for_witness(stock), act, plik)


if __name__ == "__main__":
    main()
