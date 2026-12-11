# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-34bb3140cf38860950087c000313f61f1643d90a3c5ab980e76c332c6953b243`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `eda0ff09846e2a77036af22369b27eebab2322a18140cf9aaae71868aa90def7`
- Inputs SHA-256: `c77d46f9f94cbbb2cae914394185455591b111f54522c2dc1ccb7913897b8ee9`
- Body SHA-256: `e4aaca820edf7aaf894e088799b454c21fab02c8804738afdce7ed40dc4d730f`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=2, candidate_assumptions=23, price=103
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.cand.thermal_neutrinos`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
