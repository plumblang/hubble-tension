# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9300fa6275f3264be138a6883e6c520dda0aea5c4812437e9e105a4c2be4d8b7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `46ce5d3cacd269e213422028bc0f9328ac77c123432489f41bbfbc7eb5c50964`
- Inputs SHA-256: `2fb687dc8da009abdbaa5287a24242fd46a1360da36deee57721d132cda35ea5`
- Body SHA-256: `8e2a50fe13380106ebd2d1e9486adc708eeba3dbd24f9a5364b1445551240cbc`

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
