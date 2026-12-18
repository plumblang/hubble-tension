"""Match the printed and numeric data and test the distance-cancelling contrast."""

from fractions import Fraction

import numpy as np

from cluster_fit import table
from gas_names import match
from gas_pair import TREATMENTS, pairs
from ratio_proof import claim
from releases import options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Compare the two tables at their printed precision. They are correlated
-- reductions. Each named row must have one and only one numeric counterpart.
-- All redshifts in each table are exact multiples of the printed 0.001.
-- No assertion about the authors' cosmological chains follows from a name match.
-- See gas_names.csv and gas_pairs.csv for both assignments and source units.
def U(A,h,d,e,b,m) = A + (e-1.065*b)*(h+d) - 1.5*d + b*(m+d)
def V(B,d) = B-d/2
def power(e,b) = 3-2*b-2*(e-1.065*b)
claim distance_cancels:
  forall A in [-5,2], forall B in [-2,2], forall h in [-2,2], forall d in [-2,2],
  forall e in [0.2,0.6], forall b in [-0.1,0.1], forall m in [-4,4],
  U(A,h,d,e,b,m)-power(e,b)*V(B,d)-b*m == A-power(e,b)*B+(e-1.065*b)*h
  expect conditional_result
  by exact_symbolic
claim differential_calibration:
  forall A in [-5,5], forall B in [-5,5], forall x in [-10,10], forall y in [-10,10],
    (A + x - 2.22*B)-(A + y - 2.22*B) == x-y
  expect conditional_result
  by exact_symbolic
-- For b=0 and e=.39, log H relative to 70, up to an unknown common additive term.
-- The two reference angular distances use the two listed redshifts of one object.
def lograte(f,p,a,h,g,w) =
  ln(h/70) + (ln(f) - 2.22*(ln(p) - ln(1+a*0.09) - ln(w/g)/2))/0.39
def vobs(z,u) = ((1+z)^2-(1+u)^2)/((1+z)^2+(1+u)^2)
"""


def catalog(a):
    m = match(a)
    precision = [0.0005] * 3 + [0.005] * 2 + [0.0005] * 2 + [0.005] * 2
    text = ""
    for i, key in enumerate(sorted(m.assigned, key=lambda k: m.published[k][0])):
        n = m.assigned[key]
        publ = m.published[key]
        y = m.keys[n]
        if not y[0] == publ[0] or round(y[0] * 1000) / 1000 != y[0]:
            raise ValueError(key)
        text += f"-- {key} in Table 1 matches {n} in the figure data.\n"
        qs = [f"{lit(y[0])}=={lit(publ[0])}"]
        for x, z, p in list(zip(y, publ, precision, strict=True))[1:]:
            qs.append(f"({lit(x)}-{lit(z)})^2<={lit(p)}^2")
        for peer, q in m.keys.items():
            if peer != n and q[0] == publ[0]:
                qs.append(f"({lit(q[3])}-{lit(publ[3])})^2>0.005^2")
        text += claim(f"association_{i}", " and\n    ".join(qs))
    return text


def contrast(a):
    data = pairs(a)
    text = ""
    for case in TREATMENTS:
        names, x, w, _, _, y, _, _ = data.components(case)
        terms = []
        total = Fraction(0)
        for i in np.flatnonzero(w):
            coeff = Fraction(int(np.sign(w[i])), round(1 / abs(w[i])))
            h = [
                x[i, 1],
                data.p.measurement[i],
                data.p.alpha[i],
                data.hr[i],
                data.dr[i],
                data.dw[i],
            ]
            v = f"cluster_{case}_{i}"
            text += f"-- {data.obj[i]} using the gas fraction labelled {names[i]}\n"
            text += f"def {v} = lograte({','.join(map(lit, h))})\n"
            terms.append(f"({lit(coeff)})*{v}")
            total += coeff
        if total != 0:
            raise ValueError("normalization")
        val = lit(np.exp(w @ y))
        text += claim(
            f"paired_{case}", f"(exp({tree(terms)})-({val}))^2<1/100000000000000000000"
        )
    return text


def run(a):
    text = HEADER + catalog(a) + contrast(a)
    for i, row in enumerate(table(a.out / "gas_limits.csv")):
        z = row["z"]
        for code, u, key in [
            ("release", "0.0179", "effective_v"),
            ("cmb", "0.0172", "v_from_cmb"),
        ]:
            text += claim(
                f"velocity_{i}_{code}",
                f"(299792.458*vobs({u},{z})-({row[key]}))^2<1/100000000",
            )
    proof(a, "catalog.plumb", text, "gas_checks.csv")


if __name__ == "__main__":
    run(options(extra))
