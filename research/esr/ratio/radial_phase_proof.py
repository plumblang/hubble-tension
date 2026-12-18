"""Initial-value obstructions and smooth comparisons for the local fits."""

from fractions import Fraction as Q

from growth_proof import HEADER, source
from radial_dust_proof import batched
from radial_local_test import columns, signs
from radial_transfer import CONES
from radial_transfer_proof import INTRO
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

TEXT = """-- Finite-k transfer columns (D_d,D_f,F_d,F_f) from radial_local_columns.
-- D starts at 1 and F=dD/d ln a starts at f>=0 at z=2.5. Scalar inputs
-- vanish. At a supplied redshift a row imposes a+b*f>0 on D or on F.
-- Check at a witness, or require incompatible lower and upper bounds.
-- The latter excludes all initial rates in the stated interval under
-- the sign premise at this background. Finite positive samples do not
-- prove positivity between samples. All ODE outputs are numerical inputs.
"""


def conditions(out):
    tag = "radial_smooth"
    s = TEXT + INTRO.replace("radial_transfer_design", tag + "_design").replace(
        "mode0 means", "smooth means"
    )
    s += source(out, tag, CONES).removeprefix(
        HEADER.replace("growth_design.csv", tag + "_design.csv")
    )
    data = columns(out)
    for idx, k, kind, name, y, i, j, _a, _b, M in signs(data):
        low, high = (0, None) if name == "nonnegative" else CONES[name]
        key = f"x{idx}_{kind}_k{int(1000 * float(k))}_{name}"
        if y is not None:
            checks = [f"{lit(y)}>={lit(low)}"]
            if high is not None:
                checks.append(f"{lit(y)}<={lit(high)}")
            checks.extend(f"({lit(u)})+({lit(v)})*{lit(y)}>0" for u, v in M)
        else:
            checks = []
            if i >= 0:
                a, b = M[i]
                checks.append(f"({lit(b)})>0")
                l = f"(-({lit(a)})/({lit(b)}))"
            else:
                l = lit(Q(low))
            if j >= 0:
                a, b = M[j]
                checks.append(f"({lit(b)})<0")
                h = f"(-({lit(a)})/({lit(b)}))"
            else:
                h = lit(Q(high))
            if i == j == -1:
                raise ValueError("missing sign obstruction")
            checks.append(f"{l}>={h}")
        s += batched(key, checks)
    return s


if __name__ == "__main__":
    a = options(extra)
    proof(a, "growing.plumb", conditions(a.out), "radial_phase_checks.csv")
