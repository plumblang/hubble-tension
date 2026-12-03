# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-642e9c08783fbf3534eb3b2c56460b1755328cd100931f08a92533d542c74560`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `36349bdf8c40f270d233feb23714ff6cd0bf60ca3a3125b311c856e651791be2`
- Inputs SHA-256: `039090f6e5a610144e47329826eeb85ad2f60e7224a821f36644eb70c525b9f7`
- Body SHA-256: `9b97b5c74435d692f49baea12bd7d4041eeb3d6f015abfc12d68af99facda352`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
