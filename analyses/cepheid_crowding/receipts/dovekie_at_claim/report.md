# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-a0e4428852cf8fd74736f0e6ce48086e72767783c7ebafd0f307d14eb031a4eb`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `55855ba02a2448abb064191c81a15c71a1fa3b4ed67a4929637ea174a09f1598`
- Inputs SHA-256: `cf20df540f543bbc00e90ac453773e2cb58b0ed40fa476b310b4cc9d6d22edd9`
- Body SHA-256: `e8f5170888cc0e8467278ddf2566ceb8dab8d8daa24e749fc00090549b02a3d3`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=8, price=7
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0
- Fixed Parameters: `fraction = 1`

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
| `tested_domain` | 15 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.cand.fixed_r22_crowding_template`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[692077115158726308453/18446744073709551616, 346038557579367053619/9223372036854775808] (~[37.517576, 37.517576]))  [assumptions=24, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=0]
