# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-5ea8e07de7d05e4d57983eb0ade96d2311b0b63d352778456cea4df80bbf202c`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `72b242bdd7460b69a7de7a86b5b097eaa32de53348767bf4946f8903da264a61`
- Inputs SHA-256: `dfc2045583a9bf9920185a656e5ecfccd5c5922a6e956906914d5401f6a46844`
- Body SHA-256: `3f81ffb01e28cd039ec25f0154542d5073df57f0621062394bfbe493da15578a`

## Experiment `dovekie_at_claim`

Theory `self_interacting_dark_radiation_dovekie`.
Published fit `act_sidr`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `self_interacting_dark_radiation_dovekie  fixed_slice`
- fixed `b = 0.02259426168`
- fixed `cdm = 0.1181630366`
- fixed `fluid_neff = 0.02281103436`
- fixed `little_h = 0.684357927`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=7, dropped_assumptions=6, candidate_assumptions=15, price=17
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=17  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.late_geometry` | `RegimeApproximation` | — |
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
| `tested_domain` | 14 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.cand.late_geometry`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548421124512589/281474976710656, 3774210562256357/140737488355328] (~[26.817379, 26.817379]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=1]
