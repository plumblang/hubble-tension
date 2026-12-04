# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-d1bc5600ac53aa4b306697ea8c3250170d40a2558b4b6b2980bc548ed5db89fd`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `163d75c3dd165e603aa4bb2ad48cecb3371d8fc1e69c9f20647652dbeeb37134`
- Inputs SHA-256: `99ed42af0724bc29443d5a91036054834a39e908984121eccca8fdc5285ce1b5`
- Body SHA-256: `6c052dd18b473d4e55a9926565b0b2fa28a12e7bb64e383b6024173dc628a481`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=13, price=13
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
