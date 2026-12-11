# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4cfd94f7621ccfab48c99ce0807433093fc8faab7e87f8668db17ef238a36d33`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `36b8d19a6133ad7c91064b3e07bbe338381afca49deb577310325d93d9031867`
- Inputs SHA-256: `e901443e6e8c9427f6aed8345273331e3ea8250e29ec26d30c75b8c6a5d61f56`
- Body SHA-256: `548783f67344caac1f12b7bb0539b5b8342d9982c0e2ae3c338be83188085654`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=12, price=19
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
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
