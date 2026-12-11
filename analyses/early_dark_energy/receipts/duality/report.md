# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-4f139b1cb60f52fe90cbbdec89f0d610e6efc48a3b543f3abc34813c9c525245`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `6b9db356b413bc4a75e337d92092516a2724522f80277236935b39b7450430ce`
- Inputs SHA-256: `3572b5d807dc6b573bcc59329ad6c5d508e122e6011e4e37e4db37c717892950`
- Body SHA-256: `e1591c9053d16dadf94dd44322fc3539eb2e33d7d410238addf91dbe152c3f7c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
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
