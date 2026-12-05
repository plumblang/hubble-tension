# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-1de803b8ce8c11dbfa16ea993461f27aff433ca52a7da2874cc00ff67dc5f9c3`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `2ac451639e5b24765202f8a21f456d80ba4741ba85b44ac8b1a620d2d44ec5bd`
- Inputs SHA-256: `c9fafdf6d2bf531adccd29e3235a0e3e7ef47416f44a4c24b5f520f41e493bea`
- Body SHA-256: `10b57757aabd5d7b5ebf843576ed963147239edd8dfcafc8498f97a4bc857f0d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=3, candidate_assumptions=14, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
