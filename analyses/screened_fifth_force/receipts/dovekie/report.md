# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-7c1934452a39ddcf4bf4a8532f08f8745cb8361ace4b1c3fdc2701ae4aab474b`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `3e36802772b4037ce2e596acbb0b5ee59f9d9810d9b0194cabc492d37ce4c4f0`
- Inputs SHA-256: `802d47b5506dc396167ec68e74de2c8493e84e127860c0673e242404608dbe8a`
- Body SHA-256: `69554bd73acf3e036d5133777bb433057e7e115a0df09e0737fbe903a967e16b`

## Experiment `dovekie`

Theory `screened_fifth_force_dovekie`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `des_offset`, `little_h`, `x`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `screened_fifth_force_dovekie  declared_domain`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `M_B, delay, x`
- missing premises `regime.r22_kinematic_q0j0`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=6, dropped_assumptions=1, candidate_assumptions=9, price=9
- Study admission `within_limits`
  - std.cosmology.expansion.dovekie  price <= 12  actual=9  met
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=2  met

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[692077115158726308453/18446744073709551616, 346038557579367053619/9223372036854775808] (~[37.517576, 37.517576]))  by consistency_graph  [assumptions=22, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=1]
