# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-7962bbda7be5819f57878d78c2b3997ba44beb95eb85b0f301682bef19bafdb1`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `60391d16a12e71b21943605c2bf094f49269d914ccdddff8b3b6af92b73f6d81`
- Inputs SHA-256: `3b66813ed6c11fc428993b4c4612e66b9874ef39edf1a960d6e8d0d08269cc30`
- Body SHA-256: `943bf13330615f22ed8fcb5764a6b6d2a54444cef6a3ee24230df68f488a87aa`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=12, price=28
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping, delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 3 |
| `tested_domain` | 5 |

Open premises: `numeric.gl8_quadrature`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3310013371255111/140737488355328, 6620026742510335/281474976710656] (~[23.51906, 23.51906]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
