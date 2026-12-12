#!/usr/bin/env python3
"""Replay the ACT signed-radiation minimum on four separate Plumb scopes."""
import argparse
import subprocess
import tempfile
from fractions import Fraction
from math import ceil, floor
from pathlib import Path
from typing import NamedTuple

from triage import DESI_POINT_SCOPE, ROOT, chi2, endpoint, record_receipt, run_audit, strict_json

CAMB = "51f25d8f8ffaf04d97d64cf80bc6614d912a9974dae4043cd3cb92186c1fea6f"
SOURCE = "53c1f1c0208f75223cf3da2b163187deb7310f42"
TEMPLATE = {"HighLExtrapTemplate_lenspotentialCls.dat":
            "506ddef3d81ae0b5e62b675742c87f0de09fa2b39a31fdebf3091d3e0197c44f"}


class Point(NamedTuple):
    theory: str
    scope: str
    block: str
    observations: tuple[str, ...]
    budget: str
    spectra: dict[str, tuple[int, int, str]]

    @property
    def control(self):
        return self._replace(theory=self.theory.replace("signed_", "matched_lcdm_"))

    @property
    def target(self):
        folder = "baseline" if self.theory.startswith("matched_lcdm_") else "analyses/extra_radiation"
        return f"{folder}/{self.theory}.plumb"

    @property
    def stored(self):
        return ROOT / "research/boltzmann_points/receipts" / self.theory

    @property
    def receipt(self):
        return self.stored / ("receipt.json.gz" if self.spectra else "receipt.json")


RULER = Point("signed_ruler", DESI_POINT_SCOPE, "bao_desi_dr2", ("desi_dr2_bao",), "25", {})
ACT = Point("signed_act", "std.cosmology.cmb.act_dr6_floor", "early",
            ("act_dr6_calibration_prior", "act_dr6_cmb_only"), "164.216",
            {"tt": (576, 6326, "6e-16"), "te": (576, 6326, "3e-17"), "ee": (576, 6326, "2e-17")})
PLIK = Point("signed_plik", "std.cosmology.cmb.plik_lite_floor", "early",
             ("plik_lite_calibration_prior", "plik_lite_cmb_only"), "672.755",
             {"tt": (30, 2509, "2e-18"), "te": (30, 1997, "2e-19"), "ee": (30, 1997, "1e-19")})
LENSING = Point("signed_lensing", "baseline.pr4_lensing", "lensing",
                ("planck_pr4_reconstructed_cmb_lensing",), "16.919", {"pp": (8, 2501, "3e-11")})
POINTS = (RULER, ACT, PLIK, LENSING)


def check_point(receipt, case):
    body = receipt["body"]
    point = body["backend_point"]
    if (receipt["envelope"]["execution"]["state"] != "completed"
            or receipt["envelope"]["target"] != case.target
            or point["theory"] != case.theory or point["backend"] != "camb"
            or point["version"] != "1.6.5" or point["adapter_source_revision"] != SOURCE
            or point["executable_sha256"] != CAMB or point["data_sha256"] != TEMPLATE
            or point["tier"] != "T3" or point["trust"] != "backend_evaluated"
            or body["scope_id"] != case.scope or "audit_summary" in body
            or set(body["findings"]) != {f"{case.scope}::{case.block}"}):
        raise ValueError(f"{case.theory}: wrong CAMB point, scope or solver provenance")
    finding = body["findings"][f"{case.scope}::{case.block}"]
    measures = finding["measures"]
    if (finding["disposition"].get("outcome", {}).get("outcome") != "compared"
            or tuple(row["name"] for row in finding["observed"]) != case.observations
            or measures.get("trust") != "backend_evaluated" or measures.get("tier") != "T3"
            or not 0 <= Fraction(measures["chi2"]["lo"]) <= Fraction(measures["chi2"]["hi"]) <= Fraction(case.budget)):
        raise ValueError(f"{case.theory}: comparison did not reproduce")
    quantities = point["quantities"]
    if case.spectra:
        if case.scope == LENSING.scope:
            required = {"calibration.planck_pr4_lensing_response", "regime.planck_pr4_lensing_cmbmarged",
                        "stat.planck_pr4_lensing_cmbmarged"}
            if "supersession" in measures or not required.issubset(finding["assumptions"]["assumptions"]):
                raise ValueError(f"{case.theory}: expected standalone CMB-marginalized lensing")
        elif not measures.get("supersession", "").startswith("planck_pr4_camspec_compressed -> "):
            raise ValueError(f"{case.theory}: wrong spectral replacement")
        if len(quantities) != sum(end - first for first, end, _ in case.spectra.values()):
            raise ValueError(f"{case.theory}: wrong multipole count")
        for field, (first, end, error) in case.spectra.items():
            allowance = Fraction(error)
            source = "camb.lens_potential_" if field == "pp" else "camb.lensed_"
            for ell in range(first, end):
                key = f"{field}[{ell}]"
                q = quantities.get(key)
                if (not q or q["quantity"] != source + key or q["unit"] != "Dimensionless"
                        or (field != "te" and Fraction(q["value"]) < 0)
                        or Fraction(q["declared_error"]) != allowance or Fraction(q["print_error"]) <= 0):
                    raise ValueError(f"{case.theory}: invalid multipole or allowance for {key}")
    else:
        ruler = quantities["ruler"]
        if (set(quantities) != {"ruler"} or ruler["quantity"] != "camb.drag_horizon"
                or ruler["unit"] != "Mpc" or Fraction(ruler["declared_error"]) != Fraction(1, 1000)
                or Fraction(ruler["print_error"]) != Fraction(1, 200)
                or "regime.template_near_fiducial" not in finding["assumptions"]["assumptions"]):
            raise ValueError(f"{case.theory}: wrong ruler or missing template condition")
    return finding


def reference_residuals(case, receipt, reference):
    """Compute each absolute difference beyond print rounding in the declared unit."""
    for key, row in receipt["body"]["backend_point"]["quantities"].items():
        field = key.split("[", 1)[0]
        if case.spectra:
            ell = int(key[len(field) + 1:-1])
            value = Fraction.from_float(float(reference[field][ell]))
            # Only TT, TE and EE are in microkelvin squared. PP is already dimensionless.
            if field != "pp":
                value /= 2725500**2
        else:
            value = Fraction.from_float(float(reference))
        excess = max(0, abs(value - Fraction(row["value"])) - Fraction(row["print_error"]))
        yield field, key, excess, Fraction(row["declared_error"])


class ResponseScan(NamedTuple):
    count: int
    outside: int
    maximum: Fraction
    cell: str


def resolution_scan(case, receipt, reference, score, *, outside_cells=None):
    """Quantify changes at another resolution without admitting them as a replay."""
    finding = check_point(receipt, case)
    scan = {}
    for field, key, residual, allowance in reference_residuals(case, receipt, reference):
        if outside_cells is not None and residual > allowance:
            outside_cells.setdefault(field, set()).add(key)
        old = scan.get(field, ResponseScan(0, 0, Fraction(0), ""))
        peak, cell = max((old.maximum, old.cell), (residual, key))
        scan[field] = ResponseScan(old.count + 1, old.outside + (residual > allowance), peak, cell)
    chi2 = finding["measures"]["chi2"]
    measured = Fraction.from_float(float(score))
    if measured < 0:
        raise ValueError(f"{case.theory}: invalid chi-square")
    contained = Fraction(chi2["lo"]) <= measured <= Fraction(chi2["hi"])
    return scan, contained


def compare_reference(case, receipt, reference, score):
    """Check all printed cells and one separately calibrated likelihood at this point."""
    finding = check_point(receipt, case)
    maxima = {}
    for field, key, excess, allowance in reference_residuals(case, receipt, reference):
        if excess > allowance:
            raise ValueError(f"{case.theory}: reference outside allowance at {key}")
        maxima[field] = max(maxima.get(field, (0, "")), (excess, key))
    measures = finding["measures"]
    if not Fraction(measures["chi2"]["lo"]) <= Fraction.from_float(float(score)) <= Fraction(measures["chi2"]["hi"]):
        raise ValueError(f"{case.theory}: reference score {score} outside the receipt interval")
    return maxima


def difference(point, control):
    a, b = point["measures"], control["measures"]
    return (Fraction(a["chi2"]["lo"]) - Fraction(b["chi2"]["hi"]),
            Fraction(a["chi2"]["hi"]) - Fraction(b["chi2"]["lo"]))


def compare_pair(plumb, case, left, right):
    output = subprocess.check_output([plumb, "compare", left, right, "--json"], text=True)
    verdicts = strict_json(output, "plumb compare")
    if (len(verdicts) != 1 or verdicts[0]["status"] != "comparable"
            or verdicts[0]["obligation_id"] != f"{case.scope}::{case.block}"
            or verdicts[0]["metric"] != "chi2"):
        raise ValueError(f"{case.theory}: the native comparability check refused the pair")


def replay(plumb, camb, check):
    with tempfile.TemporaryDirectory() as directory:
        for candidate in POINTS:
            pair = []
            for case in (candidate, candidate.control):
                out = Path(directory) / case.theory
                cmd = [plumb, "audit", case.target, "--scope", case.scope, "--theory", case.theory,
                       "--locked", "--camb", str(camb.resolve()), "--camb-sha256", CAMB]
                receipt, _ = run_audit(cmd, out, case.theory)
                finding = check_point(receipt, case)
                pair.append((case, out, receipt, finding))
            compare_pair(plumb, candidate, *(out / "receipt.json" for _, out, _, _ in pair))
            for case, out, receipt, finding in pair:
                record_receipt(out, case.stored, receipt, check, binary=plumb, compress=bool(case.spectra))
                print(f"{case.theory} χ² {chi2(finding)}", flush=True)
            lo, hi = difference(*(finding for _, _, _, finding in pair))
            print(f"point − control Δχ² [{endpoint(lo, floor)}, {endpoint(hi, ceil)}]", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--camb", required=True, type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the committed receipts and reports")
    args = parser.parse_args()
    replay(args.plumb, args.camb, args.check)
