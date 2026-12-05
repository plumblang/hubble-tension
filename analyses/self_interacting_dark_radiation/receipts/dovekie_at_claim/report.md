# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-f847ad96fa9b6aa49fa5ab9b5c10fc79c1367c3f3e49920fc8a57a59cd31d6f2`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `1c0b5af27c5115dad8d190cdb15293af7263c01d516d500e60f96fbc41e02ac9`
- Inputs SHA-256: `9f5c1121847e0de84060cf3665340b08de8e4ef9d8f6158973895ca90747d733`
- Body SHA-256: `037d1b8368f58b3b14f1d485c85c1b1d5e3bd63a8b367a958293cbd43d8da70e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=8, dropped_assumptions=6, candidate_assumptions=15, price=18
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548421124512963/281474976710656, 7548421124514867/281474976710656] (~[26.817379, 26.817379]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
