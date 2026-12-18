"""Audit the rates from counts and the within-plate selection contrast."""

from collections import defaultdict

from cluster_fit import table
from ratio_proof import claim
from releases import options
from spectra import coordinates

# isort: split
from render import literal
from resolution import extra, proof

HEADER = """-- SDSS DR16Q catalogue VII/289. A conditional countercheck.
-- Equal redshift widths treated as point samples, FLRW volume, common
-- transverse ruler and positive expansion. n includes targeting, angular
-- exposure, redshift success and population evolution. Constant n between
-- bins is the assumption under test. Count and exposure cuts in METHODS.
def apparent(nl,nh) = nh/nl*(ml/mh)^2
def y(n,d,h) = n*d^2/h
claim selection: forall l in [0.1,4], forall h in [0.1,4],
    forall p in [0.1,4], forall q in [0.1,4],
    y(q,mh,h)/y(p,ml,l)*(ml/mh)^2 == (q/p)*(l/h)
  expect conditional_result
  by exact_symbolic
"""


def plates(a):
    # Group terms with the same n (plate total) before exact summation.
    by_n = defaultdict(lambda: [0] * 6)
    for row in table(a.out / "spectra_plates.csv"):
        x, y, z, w = [int(row[k]) for k in ("core_l", "core_h", "other_l", "other_h")]
        if min(x + y, z + w, x + z, y + w) <= 0:
            continue
        n = x + y + z + w
        terms = (
            y * z,
            x * w,
            y,
            (x + y) * (y + w),
            (x + y) * (y + w) * (x + z) * (z + w),
            1,
        )
        by_n[n] = [v + t for v, t in zip(by_n[n], terms, strict=True)]
    text = """-- Aggregate from each plate with positive margins, retaining zero
-- cells. Processing and source membership are external. Fixed margins
-- and random labels within a plate for moments. Independence across
-- plates only for the sum of variances and conditional Cantelli bound.
claim score_identity:
  forall a in [0,5000], forall b in [0,5000], forall c in [0,5000], forall d in [0,5000],
    b*(a+b+c+d)-(a+b)*(b+d) == b*c-a*d
  expect conditional_result
  by exact_symbolic
"""
    for j, key in enumerate(("num", "den", "observed", "mu", "varsum", "plates")):
        parts = []
        for n, t in sorted(by_n.items()):
            divisor = (n, n, 1, n, n * n * (n - 1), 1)[j]
            parts.append(f"{t[j]}/{divisor}")
        text += f"def {key} = " + " + ".join(parts) + "\n"
    text += "def excess = observed-mu\n"
    text += claim(
        "within_plate",
        """plates==819 and den>0 and 3.192<num/den and num/den<3.193
    and observed==19536 and excess==num-den and 518.84<excess and excess<518.85""",
        "exact_rational",
    )
    text += claim(
        "label_moments",
        """381.69<varsum and varsum<381.70 and
    varsum/(varsum+excess^2)<0.001416""",
        "exact_rational",
    )
    return text


def source(a):
    text = ""
    for key, x in zip(("ml", "hl", "mh", "hh"), coordinates(a).y, strict=True):
        text += f"def {key} = {literal(x)}\n"
    text += HEADER
    obs = {
        v["mask"]: (int(v["N_low"]), int(v["N_high"]))
        for v in table(a.out / "spectra_counts.csv")
        if (v["redshift"], v["pair"], v["width"]) == ("primary", "bao", "0.1")
    }

    def r(key):
        l, h = obs[key]
        return f"apparent({l},{h})"

    for label, k in (
        ("combined", "all"),
        ("core", "core"),
        ("other", "other"),
        ("unlabelled", "missing"),
        ("omit", "exclude_flux_match"),
    ):
        text += f"def {label} = {r(k)}\n"
    for j in range(2):
        text += claim(
            f"disjoint_{j}",
            f"{obs['all'][j]}=={obs['core'][j]}+{obs['other'][j]}+{obs['missing'][j]}",
            "exact_rational",
        )
    text += claim(
        "apparent_rate",
        """0.55866<combined and combined<0.55868 and
    0.8342<combined*hl/hh and combined*hl/hh<0.8343 and
    0.0012<omit-combined and omit-combined<0.0013""",
        "exact_rational",
    )
    text += claim(
        "targeting",
        """1.273<core and core<1.274 and 0.219<other and other<0.220 and
    5.814<core/other and core/other<5.815 and
    core/other>(1+0.70)/(1-0.70)""",
        "exact_rational",
    )
    return text + plates(a)


if __name__ == "__main__":
    args = options(extra)
    proof(args, "targeting.plumb", source(args), "spectra_checks.csv")
