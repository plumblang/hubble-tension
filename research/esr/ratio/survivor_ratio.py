"""Rate envelopes for the two no-ruler shapes that survived both frozen calibrations."""

from math import ceil, floor

import numpy as np

from cluster_fit import table
from forest_ratio import Z, cases, invert, rate
from ratio_proof import claim
from releases import MODELS, TARGET, options, write
from sn_calibration import MAG, catalogs
from transition_proof import SCALE, projection, tree

# isort: split
from render import literal as lit
from resolution import extra, proof

G = (1 + Z) * np.log1p(Z)
PAIRS = {"exact": TARGET, "near": (0.706, 1.490)}
FORMS = {10: "b2_10_a", 12: "b2_12_c"}


def B(z, n):
    return (np.log1p(z) / np.log(3.5)) ** n


def sparse(z, n, F):
    d = (G - F) / (B(Z, n) * (F - G / (n + 1)))
    if np.min(d) < -0.98 or np.max(d) > 49:
        raise ValueError("coefficient box")
    l, h = z
    return (1 + l) / (1 + h) * (1 + d * B(h, n)) / (1 + d * B(l, n))


def run(args):
    hits = table(args.out / "strict_joint.csv")
    chosen = [
        {
            r["model"]
            for r in hits
            if r["training"] == "no_rulers"
            and r["outcome"] == "witness"
            and r["sample"] == s
        }
        for s in ("des", "des_step")
    ]
    if chosen[0] & chosen[1] != set(FORMS.values()):
        raise ValueError("different survivor set")
    rows = []
    for case in cases(args):
        f = case.bounds(3)
        for label, z in PAIRS.items():
            ref = rate(invert(f[0]), z)
            for n, name in FORMS.items():
                lo, hi = sparse(z, n, f[::-1])
                rows.append(
                    [
                        case.name,
                        label,
                        name,
                        *f,
                        ref,
                        lo,
                        hi,
                        lo - ref,
                        max(0, (lo - ref) / 6),
                    ]
                )
    write(
        args.out / "survivor_ratio.csv",
        "data pair model lower_F upper_F lcdm_max lower_R upper_R gap sigma",
        rows,
    )


def audit(args):
    # DES source spectra, light-curve standardization, selection and C enter externally.
    # Test both reductions separately. They share most of their objects.
    text = """
-- Redshifts in [0.1,0.706] from the DES sample only. Sign-separated
-- weights sum to zero. Compare each calibration separately at the same
-- 4.2 individual-error budget as the transition test. Variance propagation,
-- sign ordering, the antiderivative and monotonicity of log are premises.
def coast(m,z,h) = m - 5*ln((1+h)*ln(1+z))/ln(10)
"""
    rows = []
    for name, d in zip(("yfive", "dovekie"), catalogs(args), strict=True):
        w = d.weight()
        c, sigma, _, _ = d.contrast(w)
        part, lo, _, error, ticks = projection(name, d, w, np.zeros(len(w)), False)
        text += part
        pos = ticks[ticks > 0]
        mass = sum(pos)
        text += claim(
            name + "_mass", f"{tree(pos)} == {mass} and {mass} > 0", "exact_symbolic"
        )
        for n, key in FORMS.items():
            m = MODELS[key]
            if (
                m.p != 0
                or m.support != (n,)
                or not np.allclose(m.box()[:2, 1], [0.02, 50])
            ):
                raise ValueError("unexpected family")
            bound = MAG * np.log1p(49 * B(0.706, n) / (n + 1))
            pred = w @ (MAG * np.log1p(49 * B(d.z, n) / (n + 1)))
            a = m.evaluate(d.z, [70.0, 50.0])[1]
            if abs(pred - MAG * (w @ np.log(a / np.log1p(d.z)))) > 1e-11:
                raise ValueError("distance identity")
            # For d<0 the residual decreases. For d>=0 it lies between zero
            # and its endpoint maximum. A free zero point cancels exactly.
            text += claim(
                name + "_limit_" + str(n),
                f"""0 < u(0.706) and u(0.706) < 1
    and {lo}/100000000 - 4.2*{error}/1000000000 >
        ({mass}/{SCALE})*(5/ln(10))*ln(1+49*u(0.706)^{n}/{n + 1})""",
            )
            rows.append(
                [
                    name,
                    key,
                    d.support().sum(),
                    c,
                    sigma,
                    c - 4.2 * sigma,
                    bound,
                    pred,
                    (c - bound) / sigma,
                    c - 4.2 * sigma - bound,
                ]
            )
    if not args.replay:
        write(
            args.out / "survivor_des.csv",
            "release model rows observed sigma observed_lower model_upper at_max min_residual_sigma margin",
            rows,
        )
    return text


def source(args):
    text = """-- F = D_M / D_H at 2.33. Flat distances with one constant end coefficient.
-- Conditional on each printed Alcock-Paczynski interval separately.
def g = 3.33*ln(3.33)
def u(z) = ln(1+z)/ln(3.5)
def d_of(y,b,n) = (g-y)/(b*(y-g/(n+1)))
def predicted(a,p,q) = 1.7/2.5*(1+a*q)/(1+a*p)

claim monotone_rate: forall a in [-0.98,49], forall d in [-0.98,49],
  forall p in [0,1], forall q in [0,1],
  (1+d*q)*(1+a*p) - (1+a*q)*(1+d*p) == (d-a)*(q-p)
  expect conditional_result
  by exact_symbolic
claim positive: forall a in [-0.98,49], forall p in [0,1], 1+a*p > 0
  expect conditional_result
  by interval_enclosure
"""
    for n in FORMS:
        text += claim(
            f"decreasing_{n}",
            f"""forall a in [-0.98,49], forall d in [-0.98,49], forall p in [0,1],
  (1+d*p/{n + 1})*(1+a*p)-(1+a*p/{n + 1})*(1+d*p) == (a-d)*p*{n}/{n + 1}""",
            "exact_symbolic",
        )
    for case in cases(args):
        label = case.name
        fl, fh = case.bounds(3)
        l, h = floor(fl * 1e6 - 1) / 1e6, ceil(fh * 1e6 + 1) / 1e6
        text += f"def {label}_lo = {lit(l)}\ndef {label}_hi = {lit(h)}\n"
        if len(case.y) == 1:
            y, s = lit(case.y[0]), lit(np.sqrt(case.cov[0, 0]))
            text += claim(
                label + "_interval",
                f"{label}_lo < {y} - 3*{s} and {label}_hi > {y} + 3*{s}",
            )
        else:
            x, y = map(lit, case.y)
            a, b = map(lit, np.diag(case.cov))
            c = f"(-sqrt({a}*{b}))" if case.worst else f"({lit(case.cov[0, 1])})"
            text += f"def {label}_cost(v) = ({x}-{y}*v)^2 - 9*({a}+{b}*v^2-2*v*{c})\n"
            text += claim(
                label + "_interval",
                f"""{y}^2 > 9*{b} and {label}_lo*{y} < {x} and {label}_hi*{y} > {x}
        and {label}_cost({label}_lo) > 0 and {label}_cost({label}_hi) > 0""",
            )
        for n in FORMS:
            b = f"u(2.33)^{n}"
            key = f"{label}_{n}"
            x, y = sparse(TARGET, n, np.array([h, l]))
            low, high = floor(x * 1e6) / 1e6, ceil(y * 1e6) / 1e6
            text += f"def {key}_left = d_of({label}_hi,{b},{n})\ndef {key}_right = d_of({label}_lo,{b},{n})\n"
            text += claim(
                key + "_envelope",
                f"""{label}_lo > g/{n + 1} and {b} > 0 and {b} < 1
        and -0.98 < {key}_left and {key}_right < 49 and {key}_left < {key}_right
        and 0 < u(0.7)^{n} and u(0.7)^{n} < u(1.5)^{n} and u(1.5)^{n} < 1
        and predicted({key}_left,u(0.7)^{n},u(1.5)^{n}) > {lit(low)}
        and predicted({key}_right,u(0.7)^{n},u(1.5)^{n}) < {lit(high)}""",
            )
        text += claim(label + "_above_coasting", f"{label}_lo > g")
    return text + audit(args)


if __name__ == "__main__":
    args = options(extra)
    if not args.replay:
        run(args)
    proof(args, "survivors.plumb", source(args), "survivor_checks.csv")
