# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-749fa8ba8ea6e7c218f77472358063fdc4b51023c024d8c28882d2bff1e69f55`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `9eda676bd46a4b5c2e9e66d67f4ebe4890de9010cbcf8a85636cc957cbf48f45`
- Inputs SHA-256: `4d98bad37f2fce7076654a7c2ac22a190ed9d4252eb17be7d9ae47e2110d1345`
- Body SHA-256: `64b6fe152fdeba691b9ef7b5b8fb79a96277864fb962904a06120023aee7993a`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=13, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.velocity_index` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 1 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
