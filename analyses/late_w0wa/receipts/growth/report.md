# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-1165d855503cf23cd72eaee079d6ebb81066b5319e8b282ebafb57e69f0ce968`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `af2b2d8c1aafba3cb23691e1a1a05eaccd8936170bea92c566d92db887bd31d6`
- Inputs SHA-256: `f978745ed259bd927fc9f9343e4dcf3d5418f0a3eae13102965c8610860f1455`
- Body SHA-256: `1e266fde1d37eb03030aff8182f0f2cb4d963347dccdddc950158cb672d75ab3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=4, price=20
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
