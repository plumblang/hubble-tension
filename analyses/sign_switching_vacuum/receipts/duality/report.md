# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-038906da9a94ba9ead1c3b7c25817e1760499159ebe1a65f4d3f0a7bd01d112b`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `3d1284e6d27ae5351f50d247982105fcd1fb3f0d6d4f0575fc9beabe88ffb35d`
- Inputs SHA-256: `fcf0053e7145b6568218a64113163ff4447bb6f5ff509fe5fc19b78ebff73905`
- Body SHA-256: `3c51bd378613ae0f29357cda760bb84db4505dc5580b1540de231c08cd0c8c33`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=0, candidate_assumptions=3, price=104
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=6, ontology=2]
