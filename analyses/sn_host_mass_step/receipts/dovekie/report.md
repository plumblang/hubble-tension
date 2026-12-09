# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-a653bd50b459134d83b2ac057effb3a9b1bfed2954150dcad6b0dffaffb14183`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `6bd5dd0869ea5749f54df45af9cd7df77881ce1f5e595a116c68875d35271ed7`
- Inputs SHA-256: `20838332054ecf74b05f456558e30d9161249163356eaf1faee40e8c3fbb9f71`
- Body SHA-256: `21b7a562adce6f36707b7d6eb9920c459e78707c66c08a96fa975cb470e41230`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=2, dropped_assumptions=4, candidate_assumptions=8, price=7
- Unsatisfied Conditioning: calibration.shoes_2022_baseline

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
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
| `postulates` | 1 |
| `empirical_floor` | 12 |
| `open_premises` | 7 |
| `tested_domain` | 11 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[692077115158726308453/18446744073709551616, 346038557579367053619/9223372036854775808] (~[37.517576, 37.517576]))  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=0]
