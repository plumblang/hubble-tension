"""Generate Plumb comparison statements for direct intervals and overlapping tracers."""

import csv
import json

import numpy as np

from external import disks, masers
from observations import unique, write
from render import literal
from stacks import inputs, load, cuts, windows, BASELINE
from validation import PROBES

DEFS = """import points
import std.astronomy.ladder.megamaser_2020
import std.cosmology.lss.sixdf_2011_bao
import std.cosmology.lss.eboss_dr16_elg
import std.cosmology.lss.eboss_dr16_lya

-- Each comparison stands alone. No combined likelihood with overlapping samples.
assumption calibration.tmj: calibration
    "Within each velocity group the weighted 0.55 and 0.70 stacks trace the same formation times, stellar evolution and selection."
assumption stat.tmj_width: statistical
    "Use independent stack scales equal to the full public dt widths, as in the paper's code. Conditional sensitivity only."
assumption regime.maser: regime
    "The central mass and host share redshift. Use exact angular diameter distance for this flat late history."
role tmj.contrast: Gyr
"""


def clock_source(sample):
    g, n, m, u, v = windows(sample)[-1]
    if (g, n, m) != (0, 36, 18):
        raise ValueError("TMJ window")
    wt = u - v
    rows = ["table cohort(z, age, spread, wt)"]
    for r, w in zip(sample, wt, strict=True):
        if w:
            rows.append(
                f"  | v{r.group}_i{r.index} => {literal(r.z)}, {literal(r.t)}, {literal(r.dt)}, {literal(w)}"
            )
    return (
        "\n".join(rows)
        + """
def stack_age = sum(s in cohort, s["wt"] * s["age"])
def stack_var = sum(s in cohort, (s["wt"] * s["spread"])^2)
inference stack_contrast: tmj.contrast {
  value stack_age * 1 Gyr
  noise gaussian(sigma = sqrt(stack_var) * 1 Gyr) assuming stat.tmj_width
  derived from benchmark.desi_lrg_ages
  conditioned on matched requires calibration.tmj, regime.stellar_clock
}
"""
    )


def balanced(sample):
    chunks = []
    for g, i, j, u, v in windows(sample):
        if not g:
            continue
        for label, count, selector, sign in (("l", i, u > 0, 1), ("h", j, v > 0, -1)):
            chunks.append((f"band_{g}_{label}", sample[selector], sign / (3 * count)))
    if len(chunks) != 6:
        raise ValueError("window membership")
    return chunks


def equal_source(chunks):
    pieces = []
    for name, rows, _ in chunks:
        pieces.append(f"table {name}(z, age, spread)")
        for s in rows:
            pieces.append(
                f"  | i{s.index} => {literal(s.z)}, {literal(s.t)}, {literal(s.dt)}"
            )
    pieces.append(
        "def equal_time = "
        + " + ".join(
            f'({literal(w)}) * sum(a in {name}, a["age"])' for name, _, w in chunks
        )
    )
    pieces.append(
        "def equal_var = "
        + " + ".join(
            f'({literal(w)})^2 * sum(a in {name}, a["spread"]^2)'
            for name, _, w in chunks
        )
    )
    pieces.append("""
role tmj.balanced: Gyr
inference equal_contrast: tmj.balanced {
  value equal_time * 1 Gyr
  noise gaussian(sigma = sqrt(equal_var) * 1 Gyr) assuming stat.tmj_width
  derived from benchmark.desi_lrg_ages
  conditioned on matched requires calibration.tmj, regime.stellar_clock
}
""")
    return "\n".join(pieces)


def content(study, points):
    a = study.args
    inputs(a)
    sample = load(a.cache, BASELINE)
    hosts = list(disks(study.lib))[:5]
    chunks = balanced(sample[cuts(sample)])
    src = [DEFS, clock_source(sample[cuts(sample)]), equal_source(chunks)]
    equal = " + ".join(
        f'({literal(w)}) * sum(a in {name}, age_shift(a["z"]))' for name, _, w in chunks
    )
    for p in points:
        if p.tag != "restricted" and not (
            p.group in ("des", "des_step") and p.result.model.label in PROBES
        ):
            continue
        tag = p.tag
        name = "trial_" + tag
        text = f"""
theory {name} extends history_{tag} {{
  assume calibration.tmj, regime.geometry, regime.stellar_clock, numeric.integration,
      regime.maser, calibration.mcp2020_disks, stat.mcp2020_fiducial_flow,
      regime.template_near_fiducial, ontology.cold_dark_matter
  def age_shift(z): Gyr = (ln(1.55)-ln(1+z))/2 * sum(k in gauss_legendre_8,
      k["weight"] * clock_element(ln(1.55) + ln((1+z)/1.55) * (k["node"]+1)/2))
  def clock_element(t): Gyr = r(exp(t) - 1) / (h * (1 km/s/Mpc))
  predict tmj.contrast = sum(s in cohort, s["wt"] * age_shift(s["z"]))
  predict tmj.balanced = {equal}
  def da(z): Mpc = c / (h * (1 km/s/Mpc)) * radial(z) / (1+z)
  predict bao.eboss_elg_dv_over_rd = norm * (0.845 * radial(0.845)^2 * r(0.845))^(1/3)
  predict bao.eboss_lya_radial_dilation = eboss_dr16_lya_alpha_parallel(norm * r(2.334))
  predict bao.eboss_lya_transverse_dilation = eboss_dr16_lya_alpha_perp(norm * radial(2.334))
"""
        for host, _, _, _, _, _, z, *_ in masers(p.result, hosts):
            text += f"""  def z_{host} = {literal(z)}
  predict maser.{host}_recession = c * z_{host}
  predict maser.{host}_distance = da(z_{host})
"""
        text += f"""}}
compare age_{tag}: stack_contrast ~ {name}
  accept chi2 <= 3.841
  by gaussian_ldlt
compare equal_{tag}: equal_contrast ~ {name}
  accept chi2 <= 3.841
  by gaussian_ldlt
compare box_{tag}: moresco_2020_cc15_bounded ~ {name}
  assuming calibration.cc_bc03, regime.stellar_clock
  accept chi2 <= 25
  by gaussian_ldlt
compare sixdf_{tag}: sixdf_2011_bao ~ {name}
  assuming regime.sixdf_correlation_template, calibration.sixdf_drag_convention
  accept chi2 <= 3.841
  by gaussian_ldlt
compare forest_{tag}: eboss_dr16_lya_bao ~ {name}
  assuming regime.eboss_dr16_lya_template
  by exclusion_contour
compare elg_{tag}: eboss_dr16_elg_bao ~ {name}
  assuming regime.eboss_dr16_elg_reconstruction
  by exclusion_contour
"""
        for host, _ in hosts:
            text += f"""compare {host}_{tag}: mcp2020_{host}_distance ~ {name}
  by exclusion_contour
"""
        velocities = ", ".join(f"mcp2020_{k}_velocity" for k, _ in hosts)
        text += f"""compare flow_{tag}: {velocities} ~ {name}
  accept chi2 <= 11.0705
  by gaussian_ldlt
"""
        src.append(text)
    return "".join(src)


def summarize(study, points, receipt):
    from fractions import Fraction
    from stacks import prediction

    a = study.args
    d = json.loads(receipt.read_text(), object_pairs_hook=unique)
    digest = d["envelope"]["body_sha256"]
    findings = d["body"]["findings"]

    def lookup(f):
        with (a.out / (f + ".csv")).open() as src:
            return {r["tag"]: r for r in csv.DictReader(src)}

    flows, boxes = lookup("flows"), lookup("bounded")
    sample = load(a.cache, BASELINE)
    chunks = balanced(sample[cuts(sample)])
    mean = sum(w * s.t.sum() for _, s, w in chunks)
    sigma = np.sqrt(sum(w * w * (s.dt**2).sum() for _, s, w in chunks))
    records = []
    ages = []
    visited = set()

    def endpoints(v):
        if isinstance(v, dict):
            return [float(Fraction(v[k])) for k in ("lo", "hi")]
        return [float(Fraction(v))] * 2

    for p in points:
        tag = p.tag
        if "age_" + tag not in findings:
            continue
        r = p.result
        pred = sum(w * prediction(r, s.z).sum() for _, s, w in chunks)
        ci = ((pred - mean) / sigma) ** 2
        ages.append([tag, mean, sigma, pred, ci])
        expected = {
            "flow": float(flows[tag]["chi2_five"]),
            "equal": ci,
            "box": float(boxes[tag]["bounded_chi2"]),
        }
        for key in [
            "age",
            "equal",
            "box",
            "sixdf",
            "elg",
            "forest",
            "flow",
            *[h for h, _ in list(disks(study.lib))[:5]],
        ]:
            id = key + "_" + tag
            v = findings[id]
            visited.add(id)
            block = v["disposition"]
            if block["disposition"] == "blocked":
                result = block["reason"]
                if not (
                    key == "age"
                    and result == "circular_calibration"
                    or key in ("sixdf", "elg", "forest")
                    and result == "domain_violation"
                ):
                    raise ValueError((id, result))
                records.append([tag, key, result, "", "", "", digest])
                continue
            metric = (
                block["outcome"]
                .get("record", {})
                .get("metric", "chi2" if "chi2" in v["measures"] else "predicted")
            )
            status = block["outcome"]["outcome"]
            lo, hi = endpoints(
                v["measures"][
                    "predicted" if metric == "interval_membership" else metric
                ]
            )
            if status not in ("compared", "conflict") or key == "age":
                raise ValueError((id, status))
            if key in expected and abs(lo - expected[key]) > 1e-5:
                raise ValueError((id, lo, hi, expected[key]))
            records.append([tag, key, status, metric, lo, hi, digest])
    if visited != set(findings) or len(visited) != 180:
        raise ValueError("incomplete companion replay")
    write(
        a.out / "companions.csv", "tag check status measure lo hi body_sha256", records
    )
    write(a.out / "balanced.csv", "tag measured width predicted chi2", ages)
