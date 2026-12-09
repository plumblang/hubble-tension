# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7be70f8e1099a919fd55f73e7947b830d445a2793c5e2e35ac303c360f1f0e28`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `2643895d73455e3a59f2ea26ad035924dc483cd642ec8a803a4df9eef63c7cdf`
- Inputs SHA-256: `c68b676591809df1643f21ffdb8ea4edf59f4dec4e85b7b730f0c1555e8ea6d4`
- Body SHA-256: `1dff721abaf1a6feab18ac3b0ce277e6d00b839b669270fa36a6bea0d37267ec`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=8, price=7
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Open Goals

9 open: broken_premise=1  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.fixed_r22_crowding_template` | `RegimeApproximation` | — |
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
| `postulates` | 1 |
| `empirical_floor` | 11 |
| `open_premises` | 8 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.cand.fixed_r22_crowding_template`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=258774114694169660315130571326281813351/10633823966279326983230456482242756608 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092508809/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394823258207/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=0]
