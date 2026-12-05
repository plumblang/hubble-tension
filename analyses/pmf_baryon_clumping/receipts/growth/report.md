# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-4776a4fbe3dad166951f10e56a07384b680bf8bbcf9cda13c5166160446232e5`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `35a0ef3fe64b1be9722793033c6680cd0d9bab2e0b9b591deef6e0a1f7db67f4`
- Inputs SHA-256: `5c3f276cf18a6c12d1f953c41782ceb41ad77118098bb06bfa7d9ec4d3163ef6`
- Body SHA-256: `6be7b3e876851b2211c3ce7e5638bd85115cb246d39e5099d2f3955b83fd8c95`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=32, dropped_assumptions=3, candidate_assumptions=8, price=36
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
