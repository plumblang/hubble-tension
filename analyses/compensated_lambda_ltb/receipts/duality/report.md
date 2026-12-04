# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-a542e1cdff06f515d440acf87ab0d7866ab348c526062919519736f8fe436deb`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `2758744890f5e53549a7f9dd247fd0d66e0b879645134fc29cc80d52aa33635e`
- Inputs SHA-256: `ba4b69cfb4b7db6497eaa8a70fc8d32bd77421d99eb34a47050790840d9b39bb`
- Body SHA-256: `8ebe91ffc725f1e9d9bb21f02ac514d265d1362beea62ca827e13e2fcef52692`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
