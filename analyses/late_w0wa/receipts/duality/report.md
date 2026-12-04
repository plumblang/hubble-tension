# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-cdb47faabf2c4a5c314ffdb86a737918df8f3354b0de21b7628aaf7b67d9275b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4f9b5e75160ccb27ea76a2ea2ff94c5d5687be7daaed0f8d7f8dd0eb12686dcb`
- Inputs SHA-256: `492c9da7aa4f4a9793bd3967cd102036a6e1d1c80ad8888957b2718795c952e0`
- Body SHA-256: `5d5e1ff53380a7ed5e7d8b7f40459f53776383adb5cd56fc54ad834a08447b24`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
