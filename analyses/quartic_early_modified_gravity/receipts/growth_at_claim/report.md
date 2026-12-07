# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-acd40e2fd7bbe08521c46885c21902a3f3e4ad0bf193c55ec9c16aa8cb9bf3ad`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `00d9085e212816b6770d8aee9d3716a493b866d7fd43130736b80b2645cf7264`
- Inputs SHA-256: `da2b36fbc00a43256d1a473d641dedfcc75126f38540a117b84b360dd3c75757`
- Body SHA-256: `83b6b46d3ee3dd1cd4596e25c8b3945803846833e91f2a3a440e57acaedebcd3`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=3, candidate_assumptions=16, price=32
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | supply a reviewed bridge granting `regime.shapefit_response`, `regime.velocity_index` for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | supply a reviewed bridge granting `regime.s8_reduction` for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` |  | `regime.s8_reduction` (regime_approximation) is not discharged: Published flat LCDM S8 reduction with GR Weyl potential and survey nonlinear response |
| `unproved_assumption` | `regime.shapefit_response` |  | `regime.shapefit_response` (regime_approximation) is not discharged: T0 reference-shape screen: fiducial sound rescaling, cold+baryon normalisation and zero shape correction in DESI Eq. 4.10 |
| `unproved_assumption` | `regime.velocity_index` |  | `regime.velocity_index` (regime_approximation) is not discharged: Scale-independent linear growing mode and standard velocity-density continuity |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

- Assumptions: 0 discharged, 1 postulates, 1 calibration floor, 3 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
