"""Materialize the positive Bernstein family and controls as native point theories."""

from decimal import Decimal
from fractions import Fraction
from math import comb
from pathlib import Path

from histories import esr

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "native"


def literal(value):
    if isinstance(value, Fraction):
        if value.denominator == 1:
            return str(value.numerator)
        return f"({value.numerator} / {value.denominator})"
    return format(Decimal(str(float(value))), "f")


def powers(q):
    # Exact basis change of the archived decimal coefficients.
    n = len(q) - 1
    rational = [Fraction(literal(t)) for t in q]
    return [
        comb(n, j)
        * sum((-1) ** (j - i) * comb(j, i) * rational[i] for i in range(j + 1))
        for j in range(n + 1)
    ]


def horner(coeff):
    if len(coeff) == 1:
        return literal(coeff[0])
    return f"({literal(coeff[0])} + u * {horner(coeff[1:])})"


def coordinate(p, x):
    return {
        -1: f"({x} - 1)",
        -0.5: f"(2 * (sqrt({x}) - 1))",
        0: f"ln({x})",
        0.5: f"(2 * (1 - 1 / sqrt({x})))",
        1: f"(1 - 1 / {x})",
        2: f"((1 - 1 / {x}^2) / 2)",
    }[p]


def expansion(model, theta):
    if hasattr(model, "native"):
        return model.native(theta)
    if model.n:
        q = powers(model.coefficients(theta))
        antiderivative = horner([c / (k + 1) for k, c in enumerate(q)])
        factor = {
            -1: "1",
            -0.5: "1 / sqrt(1 + z)",
            0: "1 / (1 + z)",
            0.5: "1 / ((1 + z) * sqrt(1 + z))",
            1: "1 / (1 + z)^2",
            2: "1 / (1 + z)^3",
        }[model.p]
        return f"""  def length = {coordinate(model.p, "3.5")}
  def axis(z) = {coordinate(model.p, "(1 + z)")} / length
  def density(u) = {horner(q)}
  def area(u) = u * {antiderivative}
  override def r(z) = {factor} * density(axis(z))
  override def radial(z) = length * area(axis(z))
"""
    if model.name == "constant":
        return """  override def r(z) = 1
  override def radial(z) = z
"""
    if model.name == "cpl":
        om, w, v = map(literal, theta[1:])
        kernel = f"1 / sqrt({om} * (1+z)^3 + (1-{om}) * exp(3 * (1 + ({w}) + ({v})) * ln(1+z) - 3 * ({v}) * z / (1+z)))"
    elif model.name == "lcdm":
        kernel = f"1 / E_flat(z, {literal(theta[1])})"
    else:
        params = ", ".join(map(literal, esr(model.name, theta)))
        kernel = f"h * exp(-{model.name}(1 + z, {params}) / 2)"
    return f"""  override def r(z) = {kernel}
  override def radial(z) = z / 8 * sum(i in range(0, 4), sum(w in gauss_legendre_8,
      w["weight"] * r(z * (2 * i + 1 + w["node"]) / 8)))
"""


CLOCK = """  predict cc.bc03_rate(z) = h * (1 km/s/Mpc) / r(z)
    assuming regime.geometry, calibration.cc_bc03, regime.stellar_clock
"""
RATIOS = """  predict ratios assuming regime.geometry, numeric.integration, calibration.unknown_scale,
      regime.template_near_fiducial, ontology.cold_dark_matter {
    bao.d_m_over_r_d(z) = norm * radial(z)
    bao.d_h_over_r_d(z) = norm * r(z)
    bao.d_v_over_r_d(z) = (z * d_m_over_r_d(z)^2 * d_h_over_r_d(z))^(1/3)
  }
"""
PANTHEON = """  predict sn.pantheon_disjoint_mb(z) = mag_curve(z)
    assuming regime.geometry, numeric.integration, calibration.pantheon_disjoint
"""
LENSES = """  predict lens.b1608_time_delay_distance = lens_scale(b1608_lens_redshift, b1608_source_redshift)
    assuming regime.geometry, numeric.integration, ontology.b1608_lensing_gravity,
        regime.b1608_lens_profile, regime.b1608_stellar_kinematics, calibration.b1608_external_convergence
  predict lens.he0435_time_delay_distance = lens_scale(he0435_lens_redshift, he0435_source_redshift)
    assuming regime.geometry, numeric.integration, stat.he0435_posterior_transfer,
        ontology.he0435_lensing_gravity, regime.he0435_lens_profile,
        regime.he0435_stellar_kinematics, regime.he0435_effective_distance,
        calibration.he0435_external_convergence
"""


def render(tag, result, scope, step=False, template=True):
    m = result.model
    theory = f"history_{tag}"
    text = f"""theory {theory} extends background {{
  override def h = {literal(result.theta[0])}
  override def norm = {literal(result.amp[0])}
  override def intercept = {literal(result.intercept)}
  override def step = {literal(result.offset)}
""" + expansion(m, result.theta)
    if scope == "lenses":
        text += LENSES
    else:
        text += CLOCK
        if scope == "pp_geometry":
            text += PANTHEON
        elif scope == "des_geometry":
            assumption = ", calibration.free_step" if step else ""
            add = " + step * 1 mag" if step else ""
            text += f"""  predict split assuming regime.geometry, calibration.dovekie_split, numeric.integration{assumption} {{
    sn.dovekie_des_modulus(z) = mag_curve(z)
    sn.dovekie_legacy_modulus(z) = dovekie_des_modulus(z){add}
  }}
"""
        if template:
            text += RATIOS
    return text + f"}}\naudit {tag}: {theory} against {scope}\n"
