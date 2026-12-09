# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-6ef54e52a694ed05a1eb459f4414895da6907914b29d5bc1f78b5b288976edb2`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `d37c5c5f36b8674bfb2d7174c1aa9277f6c44998430f786f2b05c13d4bcb2102`
- Inputs SHA-256: `e86d8cd5acaa15ca0e899d81c9e599e6fbf7edae4b25222bc548944f5e692e0c`
- Body SHA-256: `001689b07397951f6eff10e228709e3267ac6128ec2bdba64c3791270de8a4ec`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=5, price=18
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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
| `empirical_floor` | 10 |
| `open_premises` | 4 |
| `tested_domain` | 4 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.chandrasekhar_luminosity`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1657202743730465/70368744177664, 6628810974921973/281474976710656] (~[23.550267, 23.550267]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=1]
