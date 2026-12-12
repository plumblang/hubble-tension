# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-912a8a721af0c09a630d7f43564f503ddbc783ea005cfa4da4ae1606c33e1108`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5e6728518a04ee1e1f651cc4ea9d8f6a56a0528f7f715479c779410c5814c9b9`
- Inputs SHA-256: `bc727cec12db818d262c44f491965231c59a05b8cd6e11d08c2b22de313bea52`
- Body SHA-256: `6c2a24396059df93fcd35afa0fd389ead77c96b7269c1684b154b3ddc52b52a1`

## Experiment `dovekie`

Theory `early_dark_energy_dovekie`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `des_offset`, `f_c`, `little_h`, `log_zc`, `theta_i`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy_dovekie  declared_domain`
- profiled `bc in [0.13, 0.15]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `b, M_B, delay, f_c, log_zc, theta_i`
- unused `theta_i`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=13, price=20
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=20  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 9 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
