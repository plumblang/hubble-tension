# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-296d0d72f577676857bcaf7f5c94883a60f6e0b3f298eb6b6bed15d90b31f5a5`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `78fba9994635f3b4bbefbec11d3b6e95640154e83d03560d157ce815ab436222`
- Inputs SHA-256: `efce78e6b1d5dfa78f7d0cf0fbc3920b52476ad13a5d9047c5a632d503539a57`
- Body SHA-256: `6d7d2449c637e59bb0a8088dd4a8bdc8a04bb6be68abf01533a6d43278726db0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=4, price=22
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
