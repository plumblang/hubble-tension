# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-aefb4190048539e91ba6c97879eadb6549d35fa7c02a87d0c4f68d118714e0e1`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `62c3642ca90442f6a50b90cff7644bd70046c384a124129f694e677fd13ae021`
- Inputs SHA-256: `bc6198d7290242aead72c54814af663edaf104dd86b7be7c5d1065fe21ab30c6`
- Body SHA-256: `27bbddbd24997a15442d23076164bcd3e9e1a55eabbb78db741f9280a150b121`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=1, price=14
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
