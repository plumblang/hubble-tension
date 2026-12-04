# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-6cf8168775515750574d4dabd6f7dd0f0a4dda13abfd058772a3627f4eff38a2`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b4ad234dc02f2331996d68ef7629cf1383e78193f62deec4cc95ccdbaa20580a`
- Inputs SHA-256: `4e23552cc4506041e3be21e0dfed1c1801c940af8545fc7e1e4d5c0a4a4a5512`
- Body SHA-256: `a69080773ad18102f1c3a290e0d8a8a917fadcc2424cdb1fe811289e3c526afe`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=4, price=20
- Also: `vacuous`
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
