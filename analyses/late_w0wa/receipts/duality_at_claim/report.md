# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-23a33125fd4dce173eb7cd5dd5e852e35272f351638266f587623cd54d22ae49`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6525ba0d8fa714ec7d641cd1d6a9c2b7d18ae16947cc5c8b7cec79ac5f0e1448`
- Inputs SHA-256: `004c26bf46186717e2d0877fa4a026c391fcde9ab1c98d7a6cde63ab1ee4d70c`
- Body SHA-256: `48fd5f211e49b9751a9d3fb3d2ad4c1f40d978cfccaa0ba6496ffa4b6500c3ac`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=23, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
