# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-4e529bb71357b04c6e995b8e45ba15744252d5922e09c01e04aa183c191364af`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `03aad38864e0108bccfd63b4629b725fd85a70d8ae9c4ebd801c0ec3670039f9`
- Inputs SHA-256: `75d45a0b944475be964ed65736c650a7cbca7d1f52d14ec6aa14b1ebad63e183`
- Body SHA-256: `15a110b7da2e0c74bf13fceb5e562adbec6798eb9551347438425528780a4686`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=1, price=20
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
