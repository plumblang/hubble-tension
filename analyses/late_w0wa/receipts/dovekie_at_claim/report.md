# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-57b1acea33f327418408387676ffe54f9508a5911248936648b31ca3d180971c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8c8b5e80574bb6c8276aefe960290a49055acecfd3a73e08e64982ef19304fa1`
- Inputs SHA-256: `755dadccb1e0f44485855a82bb1fc29a0403aec1b7fa4c2bb8c8f9a41df5c186`
- Body SHA-256: `0ea81c2757c0f095dc3c2d934fa9fefaf8347708c82560c33112866d66068c81`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=24, price=22
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 14 |
| `open_premises` | 7 |
| `tested_domain` | 17 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626488962204219271537/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413272177/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 571312925078114375571/18446744073709551616] (~[30.970936, 30.970936]))  [assumptions=30, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
