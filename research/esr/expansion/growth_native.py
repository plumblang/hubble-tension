"""Plumb replay of the conditional, externally integrated growth coordinates."""

import csv
import json

from audits import value
from observations import unique, write
from render import literal

THEORIES = {
    "lcdm": "des_lcdm",
    "scalar025": "des_b4_05_12345",
    "scalar030": "restricted",
}
MODULES = {
    "boss": ("boss_dr12_bao_rsd", "regime.boss_dr12_reconstruction_and_rsd", 16.919),
    "qso": ("eboss_dr16_qso_bao_rsd", "regime.eboss_dr16_qso_template", 7.815),
    "lrg": ("eboss_lrg_dr16_bao_rsd", "regime.eboss_gr_reconstruction", 7.815),
}
DECL = """import points
import std.cosmology.lss.boss_dr12
import std.cosmology.lss.eboss_dr16_qso
import std.cosmology.lss.growth

assumption regime.growth_ode: regime
    "Late flat GR, separately conserved pressureless matter and a smooth remainder on the survey scales. The factor D' is externally integrated in ln(a) and normalized by D(0). No primordial spectrum is inferred."
assumption calibration.growth_normalization: calibration
    "Fit sigma8 today on the complete BOSS vector for this background and starting mode. BOSS is training. Each other vector is a separate, conditional check."
"""


def rows(out):
    with (out / "growth.csv").open() as f:
        fs = {
            (r["completion"], r["initial_f"], float(r["z"])): r["Dprime"]
            for r in csv.DictReader(f)
            if r["k_h_Mpc"] == "0"
        }
    with (out / "growth_checks.csv").open() as f:
        for row in csv.DictReader(f):
            variant, initial = row["completion"], row["initial_f"]
            tag = variant + "_f" + str(int(float(initial) * 10))
            values = {
                z: fs[variant, initial, z] for z in (0.38, 0.51, 0.61, 0.698, 1.48)
            }
            yield tag, THEORIES[variant], row, values


def content(out):
    text = DECL
    for tag, history, r, fs in rows(out):
        name = "dust_" + tag
        om = {
            "lcdm": "from the reference fit",
            "scalar025": "0.25",
            "scalar030": "0.30",
        }[r["completion"]]
        vector = "\n      ".join(
            f"if z == {literal(z)} then {literal(v)} else" for z, v in fs.items()
        )
        text += f"""
-- Omega_m {om}, f(z=2.5) = {r["initial_f"]}. Only the five listed redshifts.
theory {name} extends history_{history} {{
  assume ontology.cold_dark_matter, regime.template_near_fiducial, regime.geometry,
      numeric.integration, calibration.unknown_scale, regime.growth_ode, calibration.growth_normalization
  predict bao.boss_dm_scaled_mpc(z) = boss_dr12_dm_coordinate(norm * radial(z))
  predict bao.boss_h_scaled_km_s_mpc(z) = boss_dr12_h_coordinate(norm * r(z))
  predict growth.f_sigma8(z) = {literal(r["s8"])} * (
      {vector} 1 / 0)
}}
"""
        for block, (sample, transfer, budget) in MODULES.items():
            text += f"""compare {block}_{tag}: {sample} ~ {name}
  assuming {transfer}
  accept chi2 <= {budget}
  by gaussian_ldlt
"""
    return (
        text
        + """
compare no_template: eboss_dr16_qso_bao_rsd ~ dust_lcdm_f10
  expect blocked incompatible_conditioning from regime.eboss_dr16_qso_template
  by gaussian_ldlt
compare shared_cmass: boss_dr12_bao_rsd, eboss_lrg_dr16_bao_rsd ~ dust_lcdm_f10
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
"""
    )


def summarize(out, receipt):
    data = json.loads(receipt.read_text(), object_pairs_hook=unique)
    digest = data["envelope"]["body_sha256"]
    checks = data["body"]["findings"]
    records = []
    for tag, _, r, _ in rows(out):
        for block, (_, _, budget) in MODULES.items():
            key = block + "_" + tag
            finding = checks.pop(key)
            score = value(finding["measures"])
            status = finding["disposition"]["outcome"]["outcome"]
            expected = float(r[block + "_total"])
            if abs(score - expected) > 1e-5 or status != (
                "compared" if expected <= budget else "conflict"
            ):
                raise ValueError((key, status, score, expected))
            records.append([key, status, score, expected, digest])
    for key, reason in [
        ("no_template", "incompatible_conditioning"),
        ("shared_cmass", "unknown_dataset_dependence"),
    ]:
        if checks.pop(key)["disposition"]["reason"] != reason:
            raise ValueError(key)
        records.append([key, reason, "", "", digest])
    if checks or len(records) != 29:
        raise ValueError("growth findings")
    write(
        out / "growth_native.csv",
        "comparison outcome chi2 numerical body_sha256",
        records,
    )
