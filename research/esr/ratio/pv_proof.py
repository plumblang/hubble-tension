"""Use the standard BOSS, eBOSS, DESI velocity and Said modules, one at a time."""

import csv

import numpy as np

from checks import literal, project
from cluster_fit import table
from control_growth import ZAT, derivatives, histories
from menu_verify import render
from pv_data import DATA
from releases import Library, options, write

# isort: split
from audits import MODULES, value
from render import SOURCE
from resolution import extra

HEADER = """import bridge
import std.cosmology.lss.boss_dr12
import std.cosmology.lss.eboss_dr16_qso
import std.cosmology.lss.growth
import std.cosmology.lss.peculiar_velocities
import std.cosmology.lss.desi_dr1_peculiar_velocities
import std.cosmology.lss.sixdf_2011_bao (sixdf_2011_bao)

assumption regime.late_dust: regime
    "Flat GR and conserved cold matter. Use the smooth subhorizon approximation, conditional on the specified late growing initial mode and the external ODE solution only at the tabulated redshifts."
assumption calibration.boss_amplitude: calibration
    "Use the fitted BOSS amplitude as exact for each fixed-point check. BOSS is training. Separate sensitivity tables propagate its uncertainty."

theory velocity_probe {
  param fsig
  assume regime.velocity_index
  predict growth.f_sigma8 = fsig
}
compare missing_velocity_template: desi_dr1_pv_fsigma8 ~ velocity_probe
  at fsig = 0.45
  accept chi2 <= 3.841
  expect blocked incompatible_conditioning from regime.desi_dr1_pv_templates
  by gaussian_ldlt
compare missing_velocity_field: said_2020_fsigma8 ~ velocity_probe
  at fsig = 0.35
  accept chi2 <= 3.841
  expect blocked incompatible_conditioning from calibration.said_2020_field_and_distances
  by gaussian_ldlt
compare overlapping_local_velocities: said_2020_fsigma8, sixdf_2011_bao ~ velocity_probe
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
compare overlapping_desi_volumes: desi_dr1_pv_fsigma8, desi_dr2_bao ~ velocity_probe
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
"""

TESTS = [
    ("boss", "boss_dr12_bao_rsd", "regime.boss_dr12_reconstruction_and_rsd", 16.919),
    ("qso", "eboss_dr16_qso_bao_rsd", "regime.eboss_dr16_qso_template", 7.815),
    ("lrg", "eboss_lrg_dr16_bao_rsd", "regime.eboss_gr_reconstruction", 7.815),
    ("desi", "desi_dr1_pv_fsigma8", "regime.desi_dr1_pv_templates", 3.841),
    ("said", "said_2020_fsigma8", "calibration.said_2020_field_and_distances", 3.841),
]
REFUSED = (
    "missing_velocity_template",
    "missing_velocity_field",
    "overlapping_local_velocities",
    "overlapping_desi_volumes",
)


def run(a):
    if a.future:
        from window_growth import histories as studies

        tag, inputs = "window_pv", "window_growth"
    else:
        tag, inputs = "pv", "control_growth"
        studies = histories
    lib = Library(a.std)
    b = lib.data("pv_desi_dr1_consensus.table.json")["rows"][0]
    axes = lib.data("pv_desi_dr1_consensus.axes.json")["items"][0]
    v = lib.data("pv_desi_dr1_consensus.cov.json")
    if (
        axes["id"] != b["label"]
        or axes["coordinate"] != "z=0.07"
        or v["labels"] != [axes["id"]]
        or b["values"]["value"] != "0.4497"
        or v["entries"] != [["0.00300304"]]
    ):
        raise ValueError("DESI summary")
    files = {k: (SOURCE / k).read_text() for k in MODULES}
    records = {
        (r["sample"], r["model"], r["law"], float(r["initial"])): r
        for r in table(a.out / (inputs + ".csv"))
    }
    data = {r[0]: r[4:7] for r in DATA if r[0] in ("desi", "said")}
    text = HEADER
    expected = {}
    for s, k, law, bg in studies(a):
        shape = f"metric_{s}_{k}_{law}"
        t = bg.r.theta
        text += f"""
theory {shape} extends background {{
  override def h = {literal(t[0])}
  override def norm = {literal(bg.r.amp[0])}
{render(bg.r.model, t)}}}
"""
        for ini, fs in derivatives(bg):
            row = records[s, k, law, ini]
            amp = float(row["amplitude"])
            name = shape + "_f" + str(round(ini * 10))
            dispatch = "\n    ".join(
                f"if z == {literal(z)} then {literal(fs[np.searchsorted(ZAT, z)])} else"
                for z in [0.035, 0.07, 0.38, 0.51, 0.61, 0.698, 1.48]
            )
            text += f"""
-- d={literal(bg.om)}, initial D'= {literal(ini)} at D=1 and z=2.5
theory {name} extends {shape} {{
  assume ontology.cold_dark_matter, regime.template_near_fiducial, regime.geometry,
      numeric.integration, calibration.unknown_scale, regime.late_dust, regime.velocity_index,
      calibration.boss_amplitude
  predict bao.d_m_over_r_d(z) = norm * radial(z)
  predict bao.d_h_over_r_d(z) = norm * r(z)
  predict bao.boss_dm_scaled_mpc(z) = boss_dr12_dm_coordinate(norm * radial(z))
  predict bao.boss_h_scaled_km_s_mpc(z) = boss_dr12_h_coordinate(norm * r(z))
  predict growth.f_sigma8(z) = {literal(amp)} * (
    {dispatch} 1 / 0)
}}
"""
            for label, block, premise, limit in TESTS:
                if label in data:
                    z, y, sd = data[label]
                    loss = ((amp * fs[np.searchsorted(ZAT, z)] - y) / sd) ** 2
                else:
                    loss = float(row[label])
                result = "compared" if loss <= limit else "conflict"
                key = label + "_" + name
                text += f"""compare {key}: {block} ~ {name}
  assuming {premise}
  accept chi2 <= {limit}
  expect {result}
  by gaussian_ldlt
"""
                expected[key] = [s, k, law, row["initial"], label, result, limit, loss]
    files["velocity.plumb"] = text
    found, digest = project(a, tag, files, "velocity.plumb")
    if set(found) != set(expected) | set(REFUSED):
        raise ValueError("claims")
    rows = []
    for key, entry in found.items():
        if key in REFUSED:
            if entry["disposition"].get("reason") != (
                "incompatible_conditioning"
                if key.startswith("missing")
                else "unknown_dataset_dependence"
            ):
                raise ValueError((key, entry["disposition"]))
            continue
        f = expected[key]
        loss = value(entry["measures"])
        if (
            entry["disposition"]["outcome"]["outcome"] != f[-3]
            or abs(f[-1] - loss) > 1e-6
        ):
            raise ValueError((key, loss, f))
        rows.append([*f[:-1], format(loss, ".10g"), digest])
    path = a.out / (tag + "_native.csv")
    if a.replay:
        with path.open() as f:
            if list(csv.reader(f))[1:] != [[str(y) for y in row] for row in rows]:
                raise ValueError("changed comparison")
    else:
        write(
            path, "sample model law initial data outcome budget cost body_sha256", rows
        )
    print(len(rows), "compared or conflicted and", len(REFUSED), "refusals")


def flags(p):
    extra(p)
    p.add_argument("--future", action="store_true")


if __name__ == "__main__":
    run(options(flags))
