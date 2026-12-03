# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-5e990b77571340e95c75ac58dac23d224e03cc3fab3ae43041a377a22e6a7a8a`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `0c5290099c2b88b5b68e07f7b0fb243f4c16798f9e1a28d63aec4b7c0d4f85ab`
- Inputs SHA-256: `a929747e7bbf36b2e8eb6cdd19409207820bad6116d9b1d10b0664b288f84d3b`
- Body SHA-256: `656725149d6824a886d371d6658a8aad8592f20808d410d905e4d3e13f5cd256`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=3, candidate_assumptions=3, price=107
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
