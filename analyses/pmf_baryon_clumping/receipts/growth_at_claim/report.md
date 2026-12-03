# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-7419961abd2bde9d8c79cb568b51faa7adc5798d24e2fac54033ff95da93f2fb`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `24bf558aae9058d840bdb4559d54b400f031431ca7ed16824eb15b9b955bb2ec`
- Inputs SHA-256: `75fed8a669185664e6c3d577da0ae46b6a3b1379aaa8d199e38a7eae44868d88`
- Body SHA-256: `332e6470af2e7759bd6ca9a16490c0e93e63275143ec41935c60bccb3be6dbcb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=35, dropped_assumptions=3, candidate_assumptions=1, price=38
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
