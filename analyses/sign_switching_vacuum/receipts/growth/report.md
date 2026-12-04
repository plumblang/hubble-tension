# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-c39caaee0b39f39bf62e21fe9b68ea6d8c2faf881434d00dcb873979c1462179`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `a75ddf4f2b556905c2279110b1fa34d5b8a4024dfbeb40ce45710c3592c3ec49`
- Inputs SHA-256: `90c957bce02a7dc09d6ab60fa93d3bcef8e1e949241da38a54aaf01735983913`
- Body SHA-256: `846692ee171a5710849e314c2bd99570bc6650ccafde1d3091416e7f64d1231b`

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
