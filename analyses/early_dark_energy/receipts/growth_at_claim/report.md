# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3da3e251b288318ce59bba61129cd10fa804283e44cfd7be313cb8ff7b5beb9c`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `896b513891bdf5aabacc26408f786fc52882cd7e589fcd9f114c53304117125b`
- Inputs SHA-256: `8a4b1ddc2f924b0a3285d2c1a8be23ad9716fa40943a9a1451d5fdbe9613708e`
- Body SHA-256: `ff250b8b6fb445925d9952f37dc749040f7ad572371da1416f9a3729605109ac`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=3, candidate_assumptions=1, price=19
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
