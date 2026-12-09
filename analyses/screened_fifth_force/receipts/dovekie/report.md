# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-f31f5112c3b98cb708760c1c58e9e576478a57c7f523b3e51cd6b733c405156b`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `d6a39a8347ed07f9a52e12ca9c69d91101366bb00e4c3c8f2e165dd6318e465f`
- Inputs SHA-256: `cddfb95a4db921b2e487d720056bd4e7b99f32f3acdb2ca43c314aa1f2076bad`
- Body SHA-256: `f3c42c67e9c797666a264787befc583827860f1094b36118cd99ca763e702bd4`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=1, candidate_assumptions=9, price=9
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
| `empirical_floor` | 12 |
| `open_premises` | 7 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[692077115158726308453/18446744073709551616, 346038557579367053619/9223372036854775808] (~[37.517576, 37.517576]))  [assumptions=22, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
