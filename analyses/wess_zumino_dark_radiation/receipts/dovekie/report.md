# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-72a23b9506597dfefb3f33fc9b1056f9e964c690cb826418e3f08b5321a0e74f`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `c44c91c8f8385355f4066dd1b484fa1fccf27fb38665ab52541efe6887153cb5`
- Inputs SHA-256: `1742ff7be3b3d4f88b44e6d3ac4ad5085bb06b86267c58325f1d5cacd8f93c42`
- Body SHA-256: `e70480b45faa18218825217b40a940fb77f464cd5fb4ab522837be21ec37733a`

## Experiment `dovekie`

Theory `wess_zumino_dark_radiation_dovekie`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `des_offset`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation_dovekie  declared_domain`
- profiled `bc in [0.13, 0.16]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `b, M_B, delay, n_ir, log_zt`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=16, price=33
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=33  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_acoustic` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_late` | `RegimeApproximation` | — |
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
| `postulates` | 3 |
| `empirical_floor` | 11 |
| `open_premises` | 5 |
| `tested_domain` | 9 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.wz_acoustic`, `regime.cand.wz_late`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718187/281474976710656, 3281676799859149/140737488355328] (~[23.317716, 23.317716]))  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
