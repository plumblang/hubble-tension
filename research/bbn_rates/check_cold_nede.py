"""Cross-check the standalone Cold NEDE D/H findings from two local release files."""
import argparse
import sys
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

from prepare_spline import HERE, derivative, read_table, require, tensor_cell

sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from triage import ROOT, query, read_json

BESTFIT_SHA256 = "96c6559dbebdfb2c7ad20f8133fb4f47e29c52f6ce33e8ff2ffc5f6d732b279b"


def check_comparison(finding, b, expected):
    measures = finding["measures"]
    require(Q(measures["at.b.fixed"]) == b, "density differs from TriggerCLASS")
    require(all(Q(measures["chi2_min"][side]) == expected for side in ("lo", "hi")),
            f"wrong score for {finding['obligation_id']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help="PRIMAT_Yp_DH_ErrorMC_100_2024.dat")
    parser.add_argument("bestfit", type=Path, help="runNEDE_base_wH0.bestfit")
    parser.add_argument("--plumb", default="plumb")
    args = parser.parse_args()
    bestfit = args.bestfit.read_bytes()
    require(sha256(bestfit).hexdigest() == BESTFIT_SHA256, "expected TriggerCLASS c1fd794f best fit")
    header, row = bestfit.decode().splitlines()
    require(header.lstrip("# ").split(",")[0] == "omega_b", "unexpected first coordinate")
    b = Q(row.split()[0])
    require(Q(read_json(ROOT / "analyses/cold_nede/witness.json")["b"]) == b, "witness differs")
    baryons, radiation, grid = read_table(args.table)
    report = query(args.plumb, "check", (HERE / "cold_nede.plumb").relative_to(ROOT),
                   "--offline", "--no-cache")
    findings = report["findings"]
    checks = report["expectations"]
    require(checks.keys() == findings.keys() and all(checks.values()), "failed Plumb expectations")
    for name in ("cold_all_rho", "cold_literal_all_rho", "cold_floor", "cold_literal_floor",
                 "cold_standard_allowance", "cold_standard_spline", "cold_literal_spline"):
        premises = findings[name]["assumptions"]["assumptions"]
        require("stat.fixed_dh_marginals" in premises and "stat.primat_rate_mc" not in premises,
                f"{name} must allow arbitrary correlation")

    lo, hi, top = Q("0.0228"), Q("0.023"), Q("0.25")
    t = (b - lo) / (hi - lo)
    # Reconstruct the positive cell in both axis orders, including its DeltaN = 0 edge.
    coeff = [tensor_cell(baryons, radiation, grid, col, lo, Q(0)) for col in ("dh", "sigma")]
    cooke, width = Q("2.527e-5"), Q("3e-7")
    for dn, suffix, spline in [(Q(0), "", "cold_standard_spline"),
                               (Q("0.002"), "_literal", "cold_literal_spline")]:
        u = dn / top
        d, s = (sum(w * v * grid[x, y][col] for x, w in [(lo, 1 - t), (hi, t)]
                    for y, v in [(0, 1 - u), (top, u)]) for col in ("dh", "sigma"))
        ds, ss = (derivative([derivative(c, 0, u) for c in piece], 0, t) for piece in coeff)
        nominal = (cooke - d)**2 / (width**2 + s**2)
        floor = ((cooke - d) / (width + s))**2
        spline_floor = ((cooke - ds) / (width + ss))**2
        comparison = findings[f"primat_cold{suffix}"]
        require("stat.primat_rate_mc" in comparison["assumptions"]["assumptions"],
                "nominal comparison lacks independence premise")
        check_comparison(comparison, b, nominal)
        for name, value in [(f"cold{suffix}_floor", floor), (spline, spline_floor)]:
            require(Q(findings[name]["measures"]["value"]) == value, f"wrong floor for {name}")
        print(f"DeltaN={float(dn):.3f}  10^5 D/H={float(d*100000):.12f}  "
              f"sigma={float(s*100000):.12f}  Q={float(nominal):.9f}  "
              f"min Q={float(floor):.9f}  spline min Q={float(spline_floor):.9f}")
    parthenope = ((b - Q("0.02233")) / Q("0.00036"))**2
    check_comparison(findings["parthenope_cold"], b, parthenope)
    print(f"PArthENoPE D-3nu Q={float(parthenope):.9f}  Plumb expectations passed={len(checks)}")


if __name__ == "__main__":
    main()
