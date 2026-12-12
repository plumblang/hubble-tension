"""Check the bound and parameter-read evidence in a Plumb controls receipt."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from triage import read_json


PRIMARY = {
    "age": ("valcin_2026_gc_age", 9),
    "bao": ("desi_dr2_bao", 25),
    "clocks": ("moresco_2020_cc15", 25),
    "deuterium": ("cooke_2018_dh", 9),
    "early": ("planck_pr4_camspec_compressed", 9),
    "helium": ("aver_2021_yp", 9),
    "ladder": ("pantheon_plus_calibrator_mb", 9),
    "shape": ("pantheon_plus_disjoint_sn", 40),
}

PAIRWISE = {
    "early_and_ladder": ("early", "ladder"),
    "early_and_shape": ("early", "shape"),
    "ladder_and_shape": ("ladder", "shape"),
}


def verify(receipt):
    if receipt["envelope"]["execution"]["state"] != "completed":
        raise ValueError("incomplete controls check")
    body = receipt["body"]
    findings = body["findings"]
    readers = {f"reads_{name}" for name in (*PRIMARY, "same_host")}
    expected = readers | set(PAIRWISE) | {
        "screened_primary_witness", "baseline_triple",
        "ladder_at_zero_enhancement", "same_host_at_max_enhancement",
    }
    if set(findings) != expected or body["expectations"] != dict.fromkeys(expected, True):
        raise ValueError("missing controls or failed expectations")

    for check, blocks in {"screened_primary_witness": PRIMARY, **PAIRWISE}.items():
        measures = findings[check]["measures"]
        for block in blocks:
            observation, budget = PRIMARY[block]
            upper = Fraction(measures[f"{observation}.chi2.hi"])
            if upper > budget:
                raise ValueError(f"{check}: {observation} exceeds its budget")
            print(f"{check} {observation}: upper chi2 ~ {float(upper):.8g} (budget {budget})")

    tracked = {name for name in readers if "at.x" in findings[name]["measures"] and "hi" in findings[name]["measures"]["at.x"]}
    if tracked != {"reads_ladder", "reads_same_host"}:
        raise ValueError(f"unexpected x readers: {sorted(tracked)}")
    print("x readers: pantheon_plus_calibrator_mb (primary), cchp_r24_ceph_minus_trgb (companion)")

    triple = findings["baseline_triple"]["measures"]
    core = {PRIMARY[block][0] for block in ("early", "ladder", "shape")}
    if set(triple["conflict_core"].split(",")) != core:
        raise ValueError("baseline conflict certificate has the wrong observations")
    lower = Fraction(triple["conditional.chi2.lo"])
    if triple["conditional.observed"] != PRIMARY["shape"][0] or lower <= PRIMARY["shape"][1]:
        raise ValueError("baseline triple did not force the retained shape above budget")
    print(f"baseline triple: conditional retained-shape chi2 lower bound ~ {float(lower):.8g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path, help="receipt from plumb check controls.plumb")
    verify(read_json(parser.parse_args().receipt))
