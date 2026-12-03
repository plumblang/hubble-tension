# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-82f6affa6bf74802138ba0dbdf04ff484d78cb2f6f24b7c1d029f9e2d1f51eaa`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `3cf36e801048c71e536f2ae91de92925e56117f8846d1e3e98b7bba9e75ce059`
- Inputs SHA-256: `eab7a0f148f1e77f7464a02b39106298297f16fd2873c5df0705d99c2063ca66`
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
