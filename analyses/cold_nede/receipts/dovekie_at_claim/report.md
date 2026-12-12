# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-b2c0ca7744418feea4e276150709fbcaee3a6466d07d9f24ca28b13c1c8b9f63`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `117a992dbe24b0cebf8676502045071087c78bbd3c3fcc80a6deb90c9d503d7c`
- Inputs SHA-256: `b46cf6430ed92a112a5973bcd262ce58ded4214dd5f755abf7508d1bd931142a`
- Body SHA-256: `e1050f28b26985b1fe9c5003454dcd1578f8d9c33e102b1b1f2e770ba0015a3a`

## Experiment `dovekie_at_claim`

Theory `cold_nede_dovekie`.
Published fit `cold_nede`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cold_nede_dovekie  fixed_slice`
- fixed `b = 0.02296635`
- fixed `bc = 0.15353455`
- fixed `f_nede = 0.1296225`
- fixed `little_h = 0.7146053`
- fixed `log_mass = 2.574423`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=14, price=25
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=25  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891337/281474976710656, 943522075111433/35184372088832] (~[26.81651, 26.81651]))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=16, ontology=1]
