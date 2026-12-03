# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-595a5f5a481d5872c4538378086a7a1c3ca103c7ebbc626fd9815f94de1c292d`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `f4d5d8df8b8e224b00f41bdfeefdbeb26a8c37ce8e27117fcb3c567af8a8867f`
- Inputs SHA-256: `539619fd0f6e0d2f909ea1f55818397cf200f80a056eda79c694caf4574d74f0`
- Body SHA-256: `50d0795a083309239875717490fe7078d8e5225b0e984f208672fbf42f97cda2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=3, candidate_assumptions=3, price=104
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
