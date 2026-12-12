# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-54aca79885d8e4464b7d14ab4caa0a7960699338ec305b5ce950603e6e242fc9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e8a54c2a1d26f84fbf58648cb8020ec3ac8544c9ca07554495a0b610230a57bf`
- Inputs SHA-256: `20b929589610d1bebc8db91c3774a91802068421de5c4710ac2de76025cd847a`
- Body SHA-256: `e7b015bad8864e349b19bc078dc0cfc3fa3c6a87c4219b5558398ae0680bd5d1`

## Experiment `dovekie_at_claim`

Theory `extra_radiation_dovekie`.
Published fit `act_neff`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation_dovekie  fixed_slice`
- fixed `b = 0.02235638308`
- fixed `cdm = 0.1146573917`
- fixed `little_h = 0.6686827166`
- fixed `neff = 2.833508707`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=5, numeric_literals=5, dropped_assumptions=7, candidate_assumptions=14, price=17
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=17  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=5  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `regime` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
| `open_premises` | 4 |
| `tested_domain` | 14 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3579812174045675/140737488355328, 7159624348091471/281474976710656] (~[25.436095, 25.436095]))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=1]
