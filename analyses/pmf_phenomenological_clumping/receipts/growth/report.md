# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-ce07b616bf4aed59d25021f96725a7208179425a41c6f1aee362872d9418aa8b`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `6ac7b478f9c3163d95c31d1eaa92b63faf2b1837ac35903ae3dfc603b101e24e`
- Inputs SHA-256: `7b939237ba10b1ece397d5cb823b4f15acebcc3a3db8c750206342159c05b5d0`
- Body SHA-256: `d0b8a75c37303c8cd1e68e6a7ee511bc0f7914e621b24205d3dcf15591105cf7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
