# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-ef67ff994930561b1a9c76524da9ee352c55e6403fb5a0a099e6f74013c50496`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `9e9cd5f401ae069355d1c89359d2e5b8727bdd3f36f58793c5f5ef2c14ad65c9`
- Inputs SHA-256: `db278a24920ea621102fbf88535a81360ed824fe2aa82c6200f3c3a54f32cba3`
- Body SHA-256: `1dfa7f08d72ef34a81c82d6c0931a4b8e7b51a13edbf1c4780f8caf67bdc4c15`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=14, price=25
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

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
| `tested_domain` | 9 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.nede_acoustics`, `regime.cand.nede_late`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 410209599982399/17592186044416] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
