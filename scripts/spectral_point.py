#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["camb==1.6.5", "cobaya==3.6.2", "sacc==2.4", "PyYAML==6.0.4", "numpy==2.5.5", "scipy==1.18.1", "astropy==8.0.3"]
# ///
"""Score published flagship points against solver-matched flat ΛCDM controls."""

import argparse
import hashlib
import importlib.util
import inspect
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

import camb
import numpy as np
import yaml
import camb_points
from cobaya.likelihoods.base_classes import CMBlikes
from cobaya.likelihoods.planck_2018_highl_plik.TTTEEE_lite_native import TTTEEE_lite_native
from cobaya.likelihoods.planck_2018_lowl.EE import EE
from cobaya.likelihoods.planck_2018_lowl.TT import TT
from fetch_upstream import BAO, FILES, RAW, fetch
from triage import read_json

ROOT = Path(__file__).resolve().parents[1]
ACT = "https://lambda.gsfc.nasa.gov/data/act/"
ACT_CODE = "ACTCollaboration/DR6-ACT-lite/880eacb40d66722eb1c32d7b5621e91662b4d808/act_dr6_cmbonly/"
PLANCK = "https://github.com/CobayaSampler/planck_native_data/releases/download/v1/"
PR4_REVISION = "e08f1dc256f0c442662a708eb22e2cb488408fee"
PR4_ARCHIVE = "58ba0f1cda0b2d0b2dcaace225a0f8a34b109836ad44e38a53558498569fc6de"
CMBLIKES = "5b837b3f40bc57ae45ad0cbf639a28013b8c2ddbf555b3372910888fe4877881"
PLANCK_DATA = [
    (
        "plik_lite_2018_AL.zip",
        "06304103221bc692e280fb4ac92b9834fd3f6e2e27a7926fed71aadfabc08fe7",
        "planck_2018_pliklite_native",
    ),
    (
        "planck_2018_lowT.zip",
        "ca6310b737c314131e45144be85cfa0e526401e6f49592c79fcc799a43659e6d",
        "planck_2018_lowT_native",
    ),
    (
        "planck_2018_lowE.zip",
        "7537a97805952b862198b4319bf2dbc286200b945631f96583f254fd42a4183c",
        "planck_2018_lowE_native",
    ),
]
CHAINS = {
    "extra_radiation": (
        "neff/p-actlite-l-b_neff_camb",
        "a09b74445f90693d1313893dad40b7ea6be9c7b7a11dc778115e542483921c49",
    ),
    "varying_electron_mass": (
        "melec/p-actbase-l-b_melec_class",
        "b7fc7ecbf10172cfb6fcae699fa1e93f1c17cf0b8de8be5c39430411919eaca8",
    ),
}
LCDM_CHAIN = (
    "lcdm/p-actlite_lcdm_camb",
    "4cc5291f9e179511b08a7a086dfc0c91c2b3b627c99e2b81b5cbb2a482976fbc",
)
CLASS_SOURCES = {
    "early_dark_energy": (
        "mwt5345/class_ede",
        "5a131c91d657dd9a7c6364cc45b038710f8d0d97",
        "c2944b5c4f3a880073c36e86566be6270b11ee742b36d611e3c606d2025196c3",
    ),
    "varying_electron_mass": (
        "lesgourg/class_public",
        "3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3",
        "479be8294ec55618084b6aaa1a1c483ec2feef6d3e0b5cc249562787ab6e39f3",
    ),
}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def release(cache, host, path, sha):
    fetch(cache, host, path, sha)
    return cache / Path(path).name


def chain_minimum(cache, chain, sha):
    archive = release(cache, ACT, f"chains/{chain}.tar.gz", sha)
    prefix = Path(chain).name
    with tarfile.open(archive) as tar:
        body = tar.extractfile(f"{prefix}/{prefix}.minimum").read().decode()
        config = yaml.safe_load(tar.extractfile(f"{prefix}/{prefix}.input.yaml"))
    best = {key: value for value, key in re.findall(r"^\s*\d+\s+(\S+)\s+(\S+)", body, re.MULTILINE)}
    return best, config


def model_inputs(cache, name):
    witness = read_json(ROOT / "analyses" / name / "witness.json")
    if name == "early_dark_energy":
        # Jhaveri Tables II–III. H0 is printed; the sampled angle is rounded.
        point = {
            "h": ".7087",
            "omega_b": ".022606",
            "omega_cdm": ".12736",
            "fEDE": ".09",
            "log10z_c": "3.54",
            "thetai_scf": "2.76",
            "n_s": ".98393",
            "tau_reio": ".0611",
            "ln_A_s_1e10": "3.0716",
            "N_ur": "2.0328",
            "Omega_Lambda": 0,
            "Omega_fld": 0,
            "Omega_scf": -1,
            "attractor_ic_scf": "no",
            "scf_parameters": "1, 1, 1, 1, 1, 0",
            "scf_tuning_index": 3,
            "n_scf": 3,
            "CC_scf": 1,
            "non_linear": "hmcode",
            "l_linstep": 20,
            "l_max_ur": 35,
            "transfer_neglect_delta_k_S_t0": 0.17,
            "transfer_neglect_delta_k_S_e": 0.17,
        }
        coords = {
            "little_h": point["h"],
            "b": point["omega_b"],
            "bc": Decimal(point["omega_b"]) + Decimal(point["omega_cdm"]),
            "f_c": point["fEDE"],
            "log_zc": point["log10z_c"],
            "theta_i": point["thetai_scf"],
        }
        a_cal, p_cal = 1.0, 1.0
    else:
        best, config = chain_minimum(cache, *CHAINS[name])
        coords = {"little_h": Decimal(best["H0"]) / 100}
        a_cal = float(best["A_planck"])
        if name == "varying_electron_mass":
            point = dict(config["theory"]["classy"]["extra_args"])
            point.update(
                {k: best[k] for k in ("omega_b", "omega_cdm", "n_s", "tau_reio", "varying_me", "YHe")}
            )
            point.update(h=coords["little_h"], A_s=best["As"])
            coords.update(b=best["omega_b"], cdm=best["omega_cdm"], mass_ratio=best["varying_me"])
            p_cal = 1.0  # The multifrequency fit has no single ACT-lite P_act.
        else:
            point = best
            coords.update(b=best["ombh2"], cdm=best["omch2"], neff=best["nnu"])
            p_cal = float(best["P_act"])
    if any(Decimal(witness[key]) != Decimal(value) for key, value in coords.items()):
        raise ValueError(f"{name}: the flagship witness differs from the published cosmology")
    return point, a_cal, p_cal


def build_class(cache, work, name):
    repo, commit, sha = CLASS_SOURCES[name]
    archive = release(cache, "https://codeload.github.com/", f"{repo}/tar.gz/{commit}", sha)
    with tarfile.open(archive) as tar:
        tar.extractall(work, filter="data")
    src = work / f"{Path(repo).name}-{commit}"
    binary = src / "class"
    subprocess.run(
        ["make", "-j2", f"CC={os.environ.get('CC', 'gcc')} -std=gnu17", "class"],
        cwd=src,
        check=True,
        stdout=sys.stderr,
        env={**os.environ, "TMPDIR": str(work)},
    )
    print("solver", repo, commit, "binary_sha256", digest(binary))
    return binary


def class_spectra(binary, work, point, z):
    work.mkdir()
    settings = {
        "N_ncdm": 1,
        "m_ncdm": 0.06,
        "T_cmb": 2.7255,
        "YHe": "BBN",
        "recombination": "HyRec",
        "output": "tCl,pCl,lCl",
        "lensing": "yes",
        "l_max_scalars": 9000,
        **point,
        "format": "camb",
        "root": "sky-",
        "write background": "yes",
        "thermodynamics_verbose": 1,
        "write warnings": "yes",
    }
    ini = work / "point.ini"
    ini.write_text("".join(f"{k} = {v}\n" for k, v in settings.items()))
    log = subprocess.check_output([binary, ini], cwd=work, text=True)
    if "not used" in log or "WARNING: input line" in log:
        raise ValueError(log)
    rd = float(re.search(r"comoving sound horizon rs = ([\d.]+)", log)[1])
    (table,) = work.glob("sky-*background.dat")
    with table.open() as stream:
        header = next(line for line in stream if re.match(r"^#\s+1:z\s", line))
    cols = {k.strip(): int(i) - 1 for i, k in re.findall(r"(\d+):(.+?)(?=\s+\d+:|$)", header)}
    data = np.loadtxt(table)
    data = data[np.argsort(data[:, cols["z"]])]
    dm = np.interp(z, data[:, cols["z"]], data[:, cols["comov. dist."]])
    dh = 1 / np.interp(z, data[:, cols["z"]], data[:, cols["H [1/Mpc]"]])
    (lensed,) = work.glob("sky-*cl_lensed.dat")
    with lensed.open() as stream:
        cols = next(line.split() for line in stream if line.startswith("# 1:l"))
    if cols[1:6] != ["1:l", "2:TT", "3:EE", "4:BB", "5:TE"]:
        raise ValueError(f"unexpected CAMB-format columns {cols}")
    ell, tt, ee, te = np.loadtxt(lensed, usecols=(0, 1, 2, 4), unpack=True)
    if not np.array_equal(ell, np.arange(2, len(ell) + 2)):
        raise ValueError("non-contiguous lensed spectrum")
    return {k: np.pad(v, (2, 0)) for k, v in zip(("tt", "te", "ee"), (tt, te, ee))}, rd, dm, dh


def lcdm_inputs(cache):
    best, _ = chain_minimum(cache, *LCDM_CHAIN)
    # ACT DR6 extended-model analysis §III fixes this value for ΛCDM.
    return {**best, "nnu": "3.044"}


def class_control(name, point, lcdm):
    control = {
        **point,
        "h": Decimal(lcdm["H0"]) / 100,
        "omega_b": lcdm["ombh2"],
        "omega_cdm": lcdm["omch2"],
        "n_s": lcdm["ns"],
        "tau_reio": lcdm["tau"],
        "A_s": lcdm["As"],
    }
    if name == "early_dark_energy":
        # Switch off the scalar shooting and close the flat background with Λ.
        for key in (
            "fEDE", "log10z_c", "thetai_scf", "Omega_Lambda", "attractor_ic_scf",
            "scf_parameters", "scf_tuning_index", "n_scf", "CC_scf", "ln_A_s_1e10",
        ):
            del control[key]
        control["Omega_scf"] = 0
    else:
        control.update(varying_me=1, YHe=lcdm["YHe"])
    return control


def camb_params(point):
    params = camb.CAMBparams()
    params.set_cosmology(
        **{k: float(point[k]) for k in ("H0", "ombh2", "omch2", "nnu", "tau")},
        YHe=float(point["YHe"]),
        mnu=0.06,
    )
    params.InitPower.set_params(As=float(point["As"]), ns=float(point["ns"]))
    params.set_for_lmax(9000, lens_potential_accuracy=8, lens_margin=2050)
    params.Accuracy.lAccuracyBoost = 1.2
    params.min_l_logl_sampling = 6000
    params.DoLateRadTruncation = False
    return params


def camb_spectra(point, z, boosts=None):
    params = camb_params(point)
    if boosts is not None:
        params.Accuracy.lSampleBoost, params.Accuracy.AccuracyBoost, params.Accuracy.lAccuracyBoost = boosts
    results = camb.get_results(params)
    tt, ee, _, te = results.get_lensed_scalar_cls(lmax=9000, CMB_unit="muK").T
    print("solver CAMB", camb.__version__, "binary_sha256", digest(Path(camb.baseconfig.camblib._name)))
    return (
        {"tt": tt, "te": te, "ee": ee, "pp": results.get_lens_potential_cls(lmax=2500)[:, 0]},
        results.get_derived_params()["rdrag"],
        results.comoving_radial_distance(z),
        299792.458 / results.hubble_parameter(z),
    )


def pr4_likelihood(cache, work):
    if digest(Path(inspect.getfile(CMBlikes))) != CMBLIKES:
        raise ValueError("unexpected Cobaya CMBlikes implementation")
    archive = release(cache, "https://codeload.github.com/",
                      f"carronj/planck_PR4_lensing/tar.gz/{PR4_REVISION}", PR4_ARCHIVE)
    with tarfile.open(archive) as tar:
        tar.extractall(work, filter="data")
    data = work / f"planck_PR4_lensing-{PR4_REVISION}/planckpr4lensing/data_pr4"
    dataset, = data.glob("*_PS1_CMBmarged.dataset")
    return CMBlikes({"dataset_file": str(dataset)})


def scan_accuracy(point, control, z, cl, likelihoods, lensing, a_cal, p_cal):
    case = camb_points.LENSING.control if control else camb_points.LENSING
    receipt = read_json(case.receipt)
    primary = [item.control if control else item for item in (camb_points.ACT, camb_points.PLIK)]
    spectra = {p.theory: read_json(p.receipt) for p in primary}
    outside = {p.theory: {} for p in primary}
    for boosts in ((2, 1, 1.2), (2, 1.5, 1.8), (2, 2, 2)):
        other, _, _, _ = camb_spectra(point, z, boosts)
        lens_score = -2 * lensing.log_likelihood({"pp": other["pp"]})
        residuals = camb_points.compare_reference(case, receipt, other, lens_score)
        peak, key = residuals["pp"]
        shift = np.max(np.abs(other["pp"][8:] - cl["pp"][8:]))
        scores = cmb_scores(likelihoods, other, a_cal, p_cal)
        act = scores["ACT DR6 CMB-only TT TE EE"] + ((a_cal - 1) / 0.003)**2
        plik = scores["Planck Plik-lite TT TE EE"] + ((a_cal - 1) / 0.0025)**2
        print(case.theory, "boosts", boosts, f"max |ΔPP| {shift:.8g}",
              f"after print rounding {key} {float(peak):.8g}",
              f"χ² PR4 {lens_score:.8f} ACT {act:.8f} Plik {plik:.8f}", flush=True)
        for survey, score in zip(primary, (act, plik), strict=True):
            fields, inside = camb_points.resolution_scan(
                survey, spectra[survey.theory], other, score, outside_cells=outside[survey.theory])
            print(survey.theory, "boosts", boosts, "χ² in receipt", inside,
                  "outside / total and largest residual beyond print rounding",
                  ", ".join(f"{key} {row.outside}/{row.count} {row.cell} {float(row.maximum):.8g}"
                            for key, row in sorted(fields.items())), flush=True)
    for survey in primary:
        print(survey.theory, "distinct cells outside at any scanned resolution",
              ", ".join(f"{key} {len(outside[survey.theory].get(key, set()))}/{end - first}"
                        for key, (first, end, _) in survey.spectra.items()), flush=True)


def check_camb_receipts(point, cl, rd, scores, z, bao_chi2, calibration, control, lensing):
    params = camb_params(point)
    massive = Fraction(str(params.nu_mass_degeneracies[0]))
    expected = {
        "hubble": point["H0"], "ombh2": point["ombh2"], "omch2": point["omch2"],
        "massless_neutrinos": Fraction(point["nnu"]) - massive,
        "nu_mass_degeneracies": massive, "omnuh2": str(params.omnuh2),
        "helium_fraction": point["YHe"], "scalar_amp(1)": point["As"],
        "scalar_spectral_index(1)": point["ns"], "re_optical_depth": point["tau"],
    }
    # Match the native flat late-distance model. The CAMB distance score is a separate diagnostic.
    h0 = float(point["H0"])
    om = (params.ombh2 + params.omch2 + params.omnuh2) / (h0 / 100)**2
    nodes, weights = np.polynomial.legendre.leggauss(8)

    def dh(redshift):
        return 299792.458 / (h0 * np.sqrt(1 + om * ((1 + redshift)**3 - 1)))

    dm = z / 2 * (dh(np.outer(z / 2, 1 + nodes)) @ weights)
    a = float(calibration["A_planck"])
    for candidate, values, score in (
        (camb_points.RULER, rd, bao_chi2(dm, dh(z), rd)),
        (camb_points.ACT, cl, scores["ACT DR6 CMB-only TT TE EE"] + ((a - 1) / 0.003)**2),
        (camb_points.PLIK, cl, scores["Planck Plik-lite TT TE EE"] + ((a - 1) / 0.0025)**2),
        (camb_points.LENSING, cl, -2 * lensing.log_likelihood({"pp": cl["pp"]})),
    ):
        case = candidate.control if control else candidate
        receipt = read_json(case.receipt)
        body = receipt["body"]
        ini = body["backend_point"]["configuration"]
        config = dict(line.split(" = ", 1) for line in ini.splitlines()
                      if not line.startswith("#") and " = " in line)
        for key, value in expected.items():
            if Fraction(config[key]) != Fraction(value):
                raise ValueError(f"{case.theory}: CAMB setting {key} differs from the published point")
        for key in {"signed_act": ("A_act", "P_act"), "signed_plik": ("A_planck",)}.get(candidate.theory, ()):
            origin = f"{case.scope}::{case.block}"
            assumptions = body["findings"][origin]["assumptions"]["assumptions"]
            declaration = assumptions[f"{origin}::box.{key}"]["statement"]
            value = Fraction(calibration["A_planck" if key == "A_act" else key])
            if any(Fraction(bound) != value for bound in declaration.split("[", 1)[1][:-1].split(",")):
                raise ValueError(f"{case.theory}: unmatched {key} calibration")
        maxima = camb_points.compare_reference(case, receipt, values, score)
        print(case.theory, f"reference χ² {score:.8f}", "largest residuals beyond print rounding",
              ", ".join(f"{key} {float(error):.8g}" for error, key in maxima.values()), flush=True)


def cmb_likelihoods(cache, work):
    # Only the release's single likelihood source module is needed. It reads the
    # production FITS separately; the test SACC file in the Git repository differs.
    code = release(
        cache,
        RAW,
        ACT_CODE + "act_dr6_cmbonly.py",
        "6b4c88f9a53ab84715372b968d26a20f75fbd29c15849d34e87eefb0f0bdacfa",
    )
    spec = importlib.util.spec_from_file_location("act_dr6_cmbonly_release", code)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    act_file = release(
        cache,
        ACT,
        "pspipe/sacc_files/dr6_data_cmbonly.tar.gz",
        "3f057c2569211ada03759530b74848b322edc3d68d66b6b8c2db0679547dbbd8",
    )
    with tarfile.open(act_file) as tar:
        tar.extractall(work / "data/ACTDR6CMBonly", filter="data")
    for archive, sha, dataset in PLANCK_DATA:
        with ZipFile(release(cache, PLANCK, archive, sha)) as bundle:
            folder = work / "data" / dataset
            bundle.extractall(folder)
            (folder / "version.dat").write_text("v1\n")
    kw = {"packages_path": str(work)}
    return module.ACTDR6CMBonly({}, **kw), TTTEEE_lite_native({}, **kw), TT({}, **kw), EE({}, **kw)


def cmb_scores(likelihoods, cl, a_cal, p_cal):
    act, plik, commander, simall = likelihoods
    return {
        "ACT DR6 CMB-only TT TE EE": act.chi_square(cl, a_cal, p_cal),
        "Planck Plik-lite TT TE EE": plik.get_chi_squared(0, cl["tt"], cl["te"], cl["ee"], a_cal),
        "Planck Commander TT": -2 * commander.log_likelihood(cl["tt"], a_cal),
        "Planck SimAll EE": -2 * simall.log_likelihood(cl["ee"], a_cal),
    }


def print_scores(name, rd, rd_ref, a_cal, p_cal, scores, reference):
    print(name, "backend-evaluated point; r_drag [Mpc]", rd, "A_cal", a_cal, "P_act", p_cal)
    print("solver-matched P-ACT-lite flat LCDM control; r_drag [Mpc]", rd_ref)
    print(f"{'Likelihood':40} {'point':>13} {'control':>13} {'point - control':>16}")
    # Match likelihoods and calibrations before subtraction. ACT and
    # full-range Plik share sky and multipoles.
    for survey, score in scores.items():
        control = reference[survey]
        if not np.all(np.isfinite([score, control])):
            raise ValueError(f"non-finite score for {survey}")
        print(f"{survey:40} {score:13.7f} {control:13.7f} {score - control:16.7f}")
    sys.stdout.flush()


def run(cache, names, check_camb=False, scan=False):
    cache.mkdir(parents=True, exist_ok=True)
    lcdm = lcdm_inputs(cache)
    for host, path, pin in FILES:
        if path.startswith(BAO):
            fetch(cache, host, path, pin)
    z, obs, role = np.loadtxt(cache / "desi_gaussian_bao_ALL_GCcomb_mean.txt", dtype=str, unpack=True)
    z, obs = z.astype(float), obs.astype(float)
    cov = np.loadtxt(cache / "desi_gaussian_bao_ALL_GCcomb_cov.txt")

    def bao_chi2(dm, dh, ruler):
        distances = {"DM_over_rs": dm, "DH_over_rs": dh, "DV_over_rs": np.cbrt(z * dm**2 * dh)}
        residual = np.array([distances[r][i] for i, r in enumerate(role)]) / ruler - obs
        return residual @ np.linalg.solve(cov, residual)

    with tempfile.TemporaryDirectory(dir=cache) as directory:
        work = Path(directory).resolve()
        likelihoods = cmb_likelihoods(cache, work)
        bao_key = "DESI DR2 conditional on BAO template"
        for name in names:
            print("evaluating", name, flush=True)
            if name == "baseline":
                cl_ref, rd_ref, dm_ref, dh_ref = camb_spectra(lcdm, z)
                reference = cmb_scores(likelihoods, cl_ref, 1.0, 1.0)
                reference[bao_key] = bao_chi2(dm_ref, dh_ref, rd_ref)
                print_scores(name, rd_ref, rd_ref, 1.0, 1.0, reference, reference)
                continue
            point, a_cal, p_cal = model_inputs(cache, name)
            if name == "extra_radiation":
                cl, rd, dm, dh = camb_spectra(point, z)
                cl_ref, rd_ref, dm_ref, dh_ref = camb_spectra(lcdm, z)
            else:
                case_dir = work / name
                case_dir.mkdir()
                binary = build_class(cache, case_dir, name)
                cl, rd, dm, dh = class_spectra(binary, case_dir / "point", point, z)
                cl_ref, rd_ref, dm_ref, dh_ref = class_spectra(
                    binary, case_dir / "control", class_control(name, point, lcdm), z,
                )
            reference = cmb_scores(likelihoods, cl_ref, a_cal, p_cal)
            reference[bao_key] = bao_chi2(dm_ref, dh_ref, rd_ref)
            scores = cmb_scores(likelihoods, cl, a_cal, p_cal)
            scores[bao_key] = bao_chi2(dm, dh, rd)
            if check_camb and name == "extra_radiation":
                lensing = pr4_likelihood(cache, work)
                check_camb_receipts(point, cl, rd, scores, z, bao_chi2, point, False, lensing)
                check_camb_receipts(lcdm, cl_ref, rd_ref, reference, z, bao_chi2, point, True, lensing)
                if scan:
                    scan_accuracy(point, False, z, cl, likelihoods, lensing, a_cal, p_cal)
                    scan_accuracy(lcdm, True, z, cl_ref, likelihoods, lensing, a_cal, p_cal)
            if name == "early_dark_energy":
                # Hold every distance and the DR2 reduction fixed; change only the ruler.
                fluid_key = "DESI DR2 with 140.7353 Mpc fluid ruler"
                scores[fluid_key] = bao_chi2(dm, dh, 140.73532346)
                reference[fluid_key] = reference[bao_key]
            print_scores(name, rd, rd_ref, a_cal, p_cal, scores, reference)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cases = ("early_dark_energy", *CHAINS)
    parser.add_argument("analysis", choices=("baseline", *cases, "all"))
    parser.add_argument("download_cache", type=Path)
    parser.add_argument("--check-camb-receipts", action="store_true",
                        help="check the signed radiation pair against the eight native CAMB receipts")
    parser.add_argument("--scan-camb-accuracy", action="store_true",
                        help="also check lensing and measure primary spectrum and score changes at three higher resolutions")
    args = parser.parse_args()
    if args.scan_camb_accuracy:
        args.check_camb_receipts = True
    if args.check_camb_receipts and args.analysis not in ("extra_radiation", "all"):
        parser.error("--check-camb-receipts needs extra_radiation or all")
    run(args.download_cache.resolve(), cases if args.analysis == "all" else (args.analysis,),
        args.check_camb_receipts, args.scan_camb_accuracy)
