# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-53cc689159a168346f9fcc09652df874ed8bcb169d94209f91604d7726a20529`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `62c3642ca90442f6a50b90cff7644bd70046c384a124129f694e677fd13ae021`
- Inputs SHA-256: `853159b03e60fa6fdb560ea44a2b088c43fd1486e8d8f229591a988e573549b3`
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
