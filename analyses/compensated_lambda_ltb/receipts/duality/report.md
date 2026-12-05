# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-0d2c452271de96a1f1761e63e27fd982166f422f9e7e93404ca70050cd319b56`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `9cbf18482444e1b19ceb7f1cb7592ef6081866967b559f492e9c67c6417368e4`
- Inputs SHA-256: `361ada3f7de13c94164d5b218390d8b8a7ee58790c94c1d8641616048247cbc3`
- Body SHA-256: `6e3efed0ae764450610432d106853b930c283c834afcc81976025549859d9b79`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=8, price=17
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
