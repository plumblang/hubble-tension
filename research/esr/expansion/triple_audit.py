"""Lock the DESI role mask and check curvature identities, scales and residuals."""

import csv
from fractions import Fraction
import json
from pathlib import Path
import tempfile

import numpy as np

from audits import call
from observations import options, unique, write
from render import literal
from resolution import extra
from search import Study
from triples import Data

SOURCE = """import std.cosmology.chronometers
import std.cosmology.lss.desi_dr2_bao
import std.cosmology.flrw
import std.math.quadrature (gauss_legendre_8)

-- The six selected rows use the original matrix and its nuisance accounting.
artifact radial_selection: Table
  from "mask.json"
  axes desi_dr2_axes
  rows 13
inference six_radial: Vector[desi_dr2_axes, Dimensionless] {
  value desi_dr2_values["value"]
  noise gaussian(cov = desi_dr2_cov) assuming stat.gaussian_compressed
  derived from desi_dr2_bao
  select mask covariate radial_selection["radial"] == 1
  conditioned on radial_reduction requires regime.template_near_fiducial, ontology.cold_dark_matter
}

assumption regime.point_shape: regime
    "R(z)=H(z)/H0 at the effective redshift. FLRW geometry for the published radial rule. 0<=z<=2.5."
assumption calibration.two_scales: calibration
    "One positive normalization for all clocks and separately one for all radial distances. No early normalization."

theory radial_law {
  param m
  param b
  param rate
  param span
  def e(z) = sqrt(1 + m * ((1+z)^3-1) + b*z/(1+z))
  predict cc.bc03_rate(z) = rate * (1 km/s/Mpc) * e(z)
    assuming regime.point_shape, calibration.two_scales, calibration.cc_bc03, regime.stellar_clock
  predict bao.d_h_over_r_d(z) = span / e(z)
    assuming regime.point_shape, calibration.two_scales
}

-- The consistency graph checks every role on the source axes before masking.
-- Supply the physical predictions even for the dropped distance coordinates.
assumption numeric.distance: numerical
    "Flat FLRW radial integrals by GL8 on four panels. The transverse rows are masked in this diagnostic."
theory shape extends radial_law {
  def area(z) = z / 8 * sum(i in range(0,4),sum(w in gauss_legendre_8,
      w["weight"]/e(z*(2*i+1+w["node"])/8)))
  predict bao.d_m_over_r_d(z) = span * area(z)
    assuming regime.point_shape, calibration.two_scales, numeric.distance
  predict bao.d_v_over_r_d(z) = span * (z * area(z)^2 / e(z))^(1/3)
    assuming regime.point_shape, calibration.two_scales, numeric.distance
}

-- With X=x^3, subtract the linear interpolation through endpoints u,w.
-- Clear the positive denominator (w^3-u^3). The constant and dust cancel.
def bend(a,c,d,u,v,w) = (w^3-u^3)*c - (w^3-v^3)*a - (v^3-u^3)*d
def dust(u,m) = 1 + m*(u^3-1)
claim flat_null: forall u in [1,3.5], forall v in [1,3.5], forall w in [1,3.5],
    forall m in [0,1], forall s in [0,1000],
    bend(s^2*dust(u,m),s^2*dust(v,m),s^2*dust(w,m),u,v,w) == 0
  expect conditional_result
  by exact_symbolic

-- For g=1-1/x, multiply the residual by u*v*w.
-- For u<v<w the right hand side is positive, so its sign identifies sign(b).
claim positive_shape: forall u in [1,3.5], forall v in [1,3.5], forall w in [1,3.5],
    bend((u-1)*v*w,(v-1)*u*w,(w-1)*u*v,u,v,w)
    == (v-u)*(w-v)*(w-u)*(u^2+v^2+w^2+u*v+u*w+v*w)
  expect conditional_result
  by exact_symbolic
claim common_gain: forall a in [0,10000], forall c in [0,10000], forall d in [0,10000],
    forall f in [0,1], forall s in [0,1000],
    s^2*c - ((1-f)*s^2*a+f*s^2*d) == s^2*(c-((1-f)*a+f*d))
  expect conditional_result
  by exact_symbolic

-- At 0.1, 0.7 and 1.5, K = (H2^2 - interpolated H2^2)/H2^2.
def coefficient = (1.7^3-1.1^3)/(2.5^3-1.1^3)
def predicted(m,b) = b*(0.7/1.7 - (1-coefficient)*0.1/1.1 - coefficient*1.5/2.5)
    / (dust(1.7,m) + b*0.7/1.7)
def overlap_test(k,e) = (1-k)*(1+e)^4 - (1-e)^4
"""
CONTROLS = """
compare missing_axis: six_radial ~ radial_law
  at m=0.3,b=0,rate=70,span=30
  assuming regime.template_near_fiducial, ontology.cold_dark_matter
  accept chi2 <= 25
  expect blocked missing_bridge
  by gaussian_ldlt

compare missing_transfer: six_radial ~ shape
  at m=0.3,b=0,rate=70,span=30
  accept chi2 <= 25
  expect blocked incompatible_conditioning
  by gaussian_ldlt

compare same_rulers: six_radial, desi_dr2_bao ~ shape
  at m=0.3,b=0,rate=70,span=30
  assuming regime.template_near_fiducial, ontology.cold_dark_matter
  accept chi2 <= 25
  expect blocked unknown_dataset_dependence
  by gaussian_ldlt
"""


def generate(study):
    lib = study.lib
    axes = lib.data("desi_dr2_bao.axes.json")["items"]
    mask = dict(
        schema_version="plumb.table/v1",
        id="radial_selection",
        axis_manifest_sha256=lib.lock["artifacts"]["data/desi_dr2_bao.axes.json"][
            "sha256"
        ],
        columns=["radial"],
        rows=[
            dict(
                label=i["id"],
                values=dict(radial="1" if i["role"] == "bao.d_h_over_r_d" else "0"),
            )
            for i in axes
        ],
    )
    text = SOURCE
    data = Data(study)
    with (study.args.out / "shape_profiles.csv").open() as f:
        subsets = {row["subset"]: row for row in csv.DictReader(f)}
    shapes = {"flat": (subsets["clock_radial"]["null_alpha"], 0), "constant": (0, 0)}
    for k in ("sn", "sn_step", "primary", "primary_step"):
        shapes[k + "_lcdm"] = (subsets[k]["null_alpha"], 0)
    shapes.update({key: (r["alpha"], r["beta"]) for key, r in subsets.items()})
    expected = {}
    for name, (m, b) in shapes.items():
        t = np.array([70.0, float(m), float(b)])
        clk, _, (rate,) = data.blocks["clocks"](t)
        geom, _, (span,) = data.blocks["radial"](t)
        if name == "primary_step":
            text += f"""
def measured_shape = predicted({m},{b})
claim bounded_target:
    measured_shape > 0.006432 and measured_shape < 0.006433
    and overlap_test(measured_shape,0.000806) < 0
    and overlap_test(measured_shape,0.000807) > 0
  expect conditional_result
  by interval_enclosure
"""
        for key, observation, premises, residual in [
            (
                "clocks",
                "moresco_2020_cc15",
                "regime.stellar_clock, calibration.cc_bc03",
                clk,
            ),
            (
                "rulers",
                "six_radial",
                "regime.template_near_fiducial, ontology.cold_dark_matter",
                geom,
            ),
        ]:
            label = name + "_" + key
            expected[label] = [
                name,
                key,
                float(m),
                float(b),
                rate,
                span,
                residual @ residual,
            ]
            text += f"""
compare {label}: {observation} ~ shape
  at m={m}, b={b}, rate={literal(rate)}, span={literal(span)}
  assuming {premises}
  accept chi2 <= 25
  expect {"conflict" if residual @ residual > 25 else "compared"}
  by gaussian_ldlt
"""
    return {
        "test.plumb": text + CONTROLS,
        "mask.json": json.dumps(mask, indent=2) + "\n",
    }, expected


def run(args):
    study = Study(args, write_overlap=False)
    files, expected = generate(study)
    path = args.scratch.resolve()
    path.mkdir(exist_ok=True, parents=True)
    binary = args.binary.resolve()
    if args.replay:
        if any((path / k).read_text() != v for k, v in files.items()):
            raise ValueError("changed measurement")
    else:
        if any(path.iterdir()):
            raise ValueError("fresh destination required")
        for k, v in files.items():
            (path / k).write_text(v)
        call(path, binary, "lock", ".")
        call(
            path,
            binary,
            "check",
            "test.plumb",
            "--locked",
            "--offline",
            "--out",
            "proof",
        )
    call(path, binary, "lock", "--check", ".")
    receipt = path / "proof/receipt.json"
    call(path, binary, "replay", receipt, "--target", "test.plumb", "--offline")
    doc = json.loads(receipt.read_text(), object_pairs_hook=unique)
    table = doc["body"]["findings"]
    rows = []
    for label, detail in expected.items():
        item = table.pop(label)
        if item["disposition"]["outcome"]["outcome"] != (
            "conflict" if detail[-1] > 25 else "compared"
        ):
            raise ValueError("rate outcome")
        v = item["measures"]["chi2"]
        ends = [
            float(Fraction(v[k] if isinstance(v, dict) else v)) for k in ("lo", "hi")
        ]
        if max(abs(p - detail[-1]) for p in ends) > 1e-6:
            raise ValueError(("row disagreement", label, ends, detail))
        rows.append([*detail, *ends, doc["envelope"]["body_sha256"]])
    for key, reason in [
        ("missing_axis", "missing_bridge"),
        ("same_rulers", "unknown_dataset_dependence"),
        ("missing_transfer", "incompatible_conditioning"),
    ]:
        if table.pop(key)["disposition"]["reason"] != reason:
            raise ValueError(key)
    for key in ("flat_null", "positive_shape", "common_gain", "bounded_target"):
        if table.pop(key)["disposition"]["outcome"]["outcome"] != "conditional_result":
            raise ValueError(key)
    if table:
        raise ValueError("extra results")
    with tempfile.TemporaryDirectory() as tmp:
        dest = args.out / "shape_native.csv"
        file = Path(tmp) / dest.name if args.replay else dest
        write(
            file,
            "source test alpha beta clock_scale ruler_scale chi2 low high body_sha256",
            rows,
        )
        if args.replay and file.read_bytes() != dest.read_bytes():
            raise ValueError("changed scores")
    print(len(rows), "comparisons, 3 refusal controls and 4 identities or bounds")


if __name__ == "__main__":
    run(options(extra))
