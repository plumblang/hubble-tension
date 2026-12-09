# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-8c099ac89fb9d3f94716e8283d94137e5a5717e93998b1b95a4a88acff31db55`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `365a409f713515f1903aae9d98f06fa40d62c20e9ff94d795cc90d3319f97d70`
- Inputs SHA-256: `204f3f09f08cca5ab65535ffd82aaa702e58308faedcc5f9f807bafce8a96619`
- Body SHA-256: `83354a4f9dbbd734a69fa9145e871eee0858d22991b3aedd3f5439b4b17cc45c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=14, price=25
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_acoustics` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_late` | `RegimeApproximation` | — |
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
| `open_premises` | 5 |
| `tested_domain` | 17 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.nede_acoustics`, `regime.cand.nede_late`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891709/281474976710656, 3774088300445917/140737488355328] (~[26.81651, 26.81651]))  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=1]
