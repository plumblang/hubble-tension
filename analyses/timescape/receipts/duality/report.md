# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-a5f2a85d995b24396f294e27a1d2c507447cab43f5fafcd76c0d5ec169dc4b8a`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `b7a97a2bb04bff02dab1fa4b2913869e9a344f141717e9d8ae6489d60bea1079`
- Inputs SHA-256: `d0d8aa4ad35aadfdbf0b38a5f6437f078d22ba472af723d3e3f10f640e7a31e8`
- Body SHA-256: `b5867868640d5d7fa2138059c0b08418a5c134530cc2197e68edb9a56f14e834`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=6, price=28
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
