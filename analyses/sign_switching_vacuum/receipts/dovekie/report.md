# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-2295e582e81918f16407171bbcc326be5ef74ea38bb6620b204ca918a772f738`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `757cddcb1131b974f876de1a69e2c7a4160ec3f7fc57c746997784a7272ddc49`
- Inputs SHA-256: `32925dcdc4e8d33b827affe008fe1b4ba6fffd473abe73de5754be7fb5b39eb4`
- Body SHA-256: `732e6d114b84ad65266a930600773eed9009ea2bbb91357f3baf60bb65ead042`

## Experiment `dovekie`

Theory `sign_switching_vacuum_dovekie`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `des_offset`, `little_h`, `mass_coordinate`, `zt`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum_dovekie  declared_domain`
- unprobed `little_h, b, cdm, mass_coordinate, zt, M_B, delay, des_offset`
- unused `delay`
- missing premises `calibration.dovekie_split, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=8, numeric_literals=97, dropped_assumptions=9, candidate_assumptions=11, price=114
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=114  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=8  exceeded

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 4 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.thermal_neutrinos`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
