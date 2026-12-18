"""Check the scale transfer at fixed historical release profiles in the Plumb standard library."""

import csv

from checks import decimal, expansion, literal, points, project, source
from heritage import PROFILES, released_cost, surveys
from joint import MAIN
from releases import FOCUS, options, write
from reserve import NONE

# isort: split
from resolution import extra

IMPORTS = """import std.cosmology.lss.boss_dr12
import std.cosmology.lss.sixdf_2011_bao
import std.cosmology.lss.sdss_mgs
import std.cosmology.lss.eboss_dr16_elg
import std.cosmology.lss.eboss_dr16_lya
"""
ASSUME = """assumption regime.legacy: regime
    "Use the two low-redshift BOSS DR12 BAO bins retained in the SDSS DR16 likelihood, with their cross-covariance. Reconstruction and effective-redshift transfer are premises."
"""
MODELS = """theory forecast extends history {
  assume regime.radial, regime.transverse, numeric.distance, calibration.single,
         regime.template_near_fiducial, ontology.cold_dark_matter
  predict bao.d_v_over_r_d(z) = amplitude * (z * radial(z)^2 * r(z))^(1/3)
  predict bao.sdss_mgs_dilation = sdss_mgs_alpha(amplitude * (0.15 * radial(0.15)^2 * r(0.15))^(1/3))
  predict bao.eboss_elg_dv_over_rd = amplitude * (0.845 * radial(0.845)^2 * r(0.845))^(1/3)
  predict bao.eboss_lya_radial_dilation = eboss_dr16_lya_alpha_parallel(amplitude * r(2.334))
  predict bao.eboss_lya_transverse_dilation = eboss_dr16_lya_alpha_perp(amplitude * radial(2.334))
}
"""
CASES = {
    "anchor": ("low_dr12", "regime.legacy", "accept chi2 <= 16.26\n  by gaussian_ldlt"),
    "sixdf": (
        "sixdf_2011_bao",
        "regime.sixdf_correlation_template, calibration.sixdf_drag_convention",
        "accept chi2 <= 4\n  by gaussian_ldlt",
    ),
    "mgs": ("sdss_mgs_bao", "regime.sdss_mgs_reconstruction", "by exclusion_contour"),
    "elg": (
        "eboss_dr16_elg_bao",
        "regime.eboss_dr16_elg_reconstruction",
        "by exclusion_contour",
    ),
    "lya": (
        "eboss_dr16_lya_bao",
        "regime.eboss_dr16_lya_template",
        "by exclusion_contour",
    ),
}


def make(args):
    low = surveys(args)[1]
    files = source({"low_dr12": (low, "boss_dr12_catalogue", "regime.legacy", 16.26)})
    files["observables.plumb"] = IMPORTS + files["observables.plumb"].replace(
        "role ap.", ASSUME + "role ap."
    ).replace(
        "Each distinct-redshift marginal is Gaussian with its tabulated covariance. Set unavailable cross-bin terms to zero. Do not pool reductions.",
        "Use the full four-coordinate Gaussian with its released cross-bin covariance. Do not pool reductions.",
    )
    contents = "import observables\n" + MODELS
    with (args.out / "grid_focus.csv").open() as stream:
        rows = {
            (v["sample"], v["training"], v["model"]): v
            for v in csv.DictReader(stream)
            if v["scale"] == "low"
        }
    expected = {}
    for s in MAIN:
        for case in (NONE, "expanded"):
            fitted = points(args.out, s, case)
            for k in FOCUS:
                tag = f"{s}_{case}_{k}"
                pt = fitted[k]
                row = rows[s, case, k]
                a, v = released_cost(low, pt)
                if float(row["amplitude"]) != a:
                    raise ValueError("anchor amplitude")
                contents += f"""
theory trial_{tag} extends forecast {{
  override def h = {literal(pt.theta[0])}
{expansion(pt.model, pt.theta)}}}
"""
                for key, (test, assume, rule) in CASES.items():
                    name = key + "_" + tag
                    contents += f"""compare {name}: {test} ~ trial_{tag}
  at amplitude = {literal(a)}
  assuming {assume}
  {rule}
"""
                    status = (
                        ("within" if v <= 16.26 else "above")
                        if key == "anchor"
                        else row[key]
                    )
                    value = v if key == "anchor" else row[key + "_cost"]
                    expected[name] = [s, case, k, key, status, value]
    files["forecasts.plumb"] = contents
    return files, expected


def run(args):
    files, expected = make(args)
    found, digest = project(args, "grids", files, "forecasts.plumb")
    if set(found) != set(expected) or set(CASES) != {*PROFILES, "anchor"}:
        raise ValueError("profile coverage")
    records = []
    for name, (s, case, k, key, state, num) in expected.items():
        f = found[name]
        d = f["disposition"]
        if state == "open":
            if d.get("reason") != "domain_violation":
                raise ValueError((name, state, d))
            records.append([s, case, k, key, "domain_violation", "", "", digest])
            continue
        expected_status = {"within": "compared", "above": "conflict"}[state]
        result = d.get("outcome", {}).get("outcome")
        if result != expected_status:
            raise ValueError((name, state, d))
        metric = "chi2" if key in ("anchor", "sixdf") else "predicted"
        u = f["measures"][metric]
        lo, hi = [decimal(u[j] if isinstance(u, dict) else u) for j in ("lo", "hi")]
        if max(abs(float(num) - lo), abs(float(num) - hi)) > 1.0e-5:
            raise ValueError((name, num, lo, hi))
        records.append([s, case, k, key, result, lo, hi, digest])
    out = args.out / "grids.csv"
    if args.replay:
        with out.open() as f:
            if list(csv.reader(f))[1:] != [
                [format(x, ".10g") if isinstance(x, float) else x for x in r]
                for r in records
            ]:
                raise ValueError("changed grids")
    else:
        write(out, "sample training model test result lower upper sha256", records)
    print("legacy Plumb tests", len(records))


if __name__ == "__main__":
    run(options(extra))
