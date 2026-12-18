"""Replay the joint witnesses as separate comparisons with identical fixed parameters."""

import csv
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace

import numpy as np

from checks import decimal, expansion, literal, points, project, source
from cross_survey import terms
from grid_proof import ASSUME, CASES, IMPORTS
from grid_proof import MODELS as RULES
from heritage import PROFILES
from joint import MAIN, Bench
from releases import MODELS, options, write
from reserve import NONE
from ruler_profile import Geometry

# isort: split
from resolution import extra

MORE = """import std.cosmology.lss.desi_dr1_full_shape
import std.cosmology.lss.growth
import std.cosmology.lss.eboss_dr16_qso
"""
CONDITIONS = """assumption regime.survey_transfer: regime
    "Adopt the fiducial transfer for each indicated catalogue including reconstruction, redshift selection, released BAO or marginalized full-shape likelihood, velocity assumptions and templates. The background alone does not establish that transfer."
assumption regime.angular: regime
    "DES Y6 full angular BAO selection and calibration apply."
assumption regime.chain: regime
    "Use the reconstructed unified-tracer quadratic from the public chain as a sensitivity alternative to the printed compression."
role legacy.da(z: cosmo.redshift) "DR14 numeric angular diameter distance times r_d,fid/r_d in Mpc."
role legacy.rate(z: cosmo.redshift) "DR14 numeric H times r_d/r_d,fid in km/s/Mpc."
"""
EXTRA_RULES = """  predict bao.d_h_over_d_m(z) = r(z) / radial(z)
  predict bao.boss_dm_scaled_mpc(z) = boss_dr12_dm_coordinate(amplitude * radial(z))
  predict bao.boss_h_scaled_km_s_mpc(z) = boss_dr12_h_coordinate(amplitude * r(z))
  predict legacy.da(z) = boss_dr12_dm_coordinate(amplitude * radial(z)) / (1 + z)
  predict legacy.rate(z) = boss_dr12_h_coordinate(amplitude * r(z))
"""


def data(geom):
    lrg = "desi_dr1_dr2_tracers"
    forest = "benchmark.sdss_desi_lya_forest_volume"
    qso = "benchmark.eboss_dr16_qso_clustering"
    y6 = "y6_angular_galaxies"
    boss = "boss_dr12_catalogue"
    blocks = {}
    for k, g, _, cut in geom.tests:
        need = ["regime.survey_transfer"]
        if k == "dr14":
            g = replace(
                g, role=np.where(g.role == "DA_scaled", "legacy.da", "legacy.rate")
            )
            parents = [qso]
        elif k in ("low", "boss", "boss_plus"):
            parents = [boss]
            if k == "low":
                need.append("regime.legacy")
            else:
                need.append("regime.boss_dr12_reconstruction_and_rsd")
        elif k in ("sdss", "plus"):
            parents = [boss, "eboss_lrg_dr16_catalogue", qso]
            need.append("regime.legacy")
        elif k in ("smooth", "combined"):
            parents = [forest]
            need.append("regime.lya_model")
        elif k in ("des_mask", "des_full"):
            parents = [y6]
            need.append("regime.mask" if k == "des_mask" else "regime.angular")
        else:
            parents = [lrg]
            if k not in ("dr1_fs", "dr1_fs_bao"):
                parents.append(forest)
                need.append("regime.lya_model")
            if k in (
                "narrow",
                "narrow_split",
                "expanded",
                "radial_narrow",
                "radial_expanded",
            ):
                need.append("regime.unified")
            if k in ("chain", "radial_chain"):
                need.append("regime.chain")
            if k in ("expanded", "chain"):
                parents.append(y6)
                need.append("regime.mask")
        blocks["gate_" + k] = (g, ", ".join(parents), ", ".join(need), cut)
    return blocks


def proposals(b, geom):
    for s in MAIN:
        trained = points(b.args.out, s, NONE)
        for k in ("lcdm", "b4_05_12345"):
            pt = trained[k]
            a = geom.allowed(pt.model, pt.theta)[0]
            yield "frozen", s, k, pt.theta, a
    with (b.args.out / "accommodation.csv").open() as f:
        for row in csv.DictReader(f):
            if row["result"] != "witness":
                continue
            theta = np.array(
                [
                    float(row[k])
                    for k in ["h", *[f"p{i}" for i in range(1, 13)]]
                    if row[k]
                ]
            )
            yield "refit", row["sample"], row["model"], theta, float(row["amplitude"])


def make(b, geom, candidates=proposals, render=expansion, models=MODELS):
    blocks = data(geom)
    files = source(blocks)
    files["observables.plumb"] = (
        IMPORTS
        + MORE
        + files["observables.plumb"]
        .replace("role ap.", ASSUME + CONDITIONS + "role ap.")
        .replace(
            "Each distinct-redshift marginal is Gaussian with its tabulated covariance. Set unavailable cross-bin terms to zero. Do not pool reductions.",
            "Use the printed or released Gaussian covariance within each panel, including available off-diagonal entries. Unreleased cross-bin terms are set to zero. Alternative reductions share objects. Never add their scores.",
        )
    )
    txt = "import observables\n" + RULES.replace("}\n", EXTRA_RULES + "}\n")
    expected = {}
    for kind, s, k, t, a in candidates(b, geom):
        tag = f"{kind}_{s}_{k}"
        m = models[k]
        txt += f"""
theory trial_{tag} extends forecast {{
  override def h = {literal(t[0])}
{render(m, t)}}}
"""
        r, i = m.evaluate(geom.z, t)
        for name, g, j, cut in geom.tests:
            key = name + "_" + tag
            block = "gate_" + name
            txt += f"""compare {key}: {block} ~ trial_{tag}
  at amplitude = {literal(a)}
  assuming {blocks[block][2]}
  accept chi2 <= {literal(cut)}
  by gaussian_ldlt
"""
            p, q, y = terms(name, g, r[j], i[j])
            v = p * a + q / a - y
            expected[key] = (kind, s, k, name, "chi2", v @ v, cut)
        for name, (_, _, v, cut) in zip(
            PROFILES,
            geom.grids.profiles.evaluate(a, r[geom.end], i[geom.end]),
            strict=True,
        ):
            block, req, decision = CASES[name]
            key = name + "_" + tag
            txt += f"""compare {key}: {block} ~ trial_{tag}
  at amplitude = {literal(a)}
  assuming {req}
  {decision}
"""
            expected[key] = (
                kind,
                s,
                k,
                name,
                "chi2" if name == "sixdf" else "predicted",
                v,
                cut,
            )
    files["joint.plumb"] = txt
    return files, expected


def batch(b, geom, candidates, label, render=expansion, models=MODELS):
    args = b.args
    files, expected = make(b, geom, candidates, render, models)
    found, digest = project(args, label, files, "joint.plumb")
    if set(found) != set(expected):
        raise ValueError("mixed release checks")
    rows = []
    for key, (kind, s, k, name, metric, value, cut) in expected.items():
        f = found[key]
        disposition = f["disposition"]
        outcome = disposition.get("outcome", {}).get("outcome")
        want = "compared" if value <= cut else "conflict"
        if kind != "frozen" and want != "compared":
            raise ValueError("witness failed")
        if not np.isfinite(value):
            if disposition.get("reason") != "domain_violation":
                raise ValueError((key, disposition))
            rows.append([kind, s, k, name, "domain_violation", "", "", digest])
            continue
        if outcome != want:
            raise ValueError((key, want, value, disposition))
        w = f["measures"][metric]
        l, h = [decimal(w[j] if isinstance(w, dict) else w) for j in ("lo", "hi")]
        if max(abs(value - l), abs(value - h)) > 1.0e-5:
            raise ValueError((key, value, l, h))
        rows.append([kind, s, k, name, outcome, l, h, digest])
    return rows


def run(b, candidates=proposals, label="shared", parts=1):
    args = b.args
    geom = Geometry(b)
    if parts == 1:
        rows = batch(b, geom, candidates, label)
    else:
        all_points = list(candidates(b, geom))

        def verify(j):
            return batch(
                b, geom, lambda _b, _g: all_points[j::parts], label + "_" + str(j)
            )

        with ThreadPoolExecutor(max_workers=min(parts, args.jobs)) as pool:
            rows = [r for group in pool.map(verify, range(parts)) for r in group]
    path = args.out / (label + "_native.csv")
    if args.replay:
        with path.open() as f:
            if list(csv.reader(f))[1:] != [
                [format(y, ".10g") if isinstance(y, float) else y for y in row]
                for row in rows
            ]:
                raise ValueError("changed shared checks")
    else:
        write(path, "kind sample model test result lower upper sha256", rows)
    print("Shared comparisons", len(rows))


if __name__ == "__main__":
    run(Bench(options(extra)))
