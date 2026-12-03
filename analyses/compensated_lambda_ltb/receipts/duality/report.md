# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-6b9b826897e7fe99aeffaaaa147a90a7243ddc26774c3dc7fe4d7d524c96882f`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `3cf36e801048c71e536f2ae91de92925e56117f8846d1e3e98b7bba9e75ce059`
- Inputs SHA-256: `913ba279a3a5015fc1da35854e22106c35fd69f4bf4178984eba849eb09f8a1a`
- Body SHA-256: `15e7275554e7867a2bb21e0f69c56f25bd32d962cbed490acd2c7079c2c8af05`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=1, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
