# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-52bddd6b720f73444ce5c6d94d08f894c41784d8f74aa4ea7bf1ea4d176a0d73`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `778d36e072efd61249e392f446298cad6ad511493607b8303b201a31e412a1e7`
- Inputs SHA-256: `ef0ace6979c38f7d8f2d2812c3bed072428a94a2f36a78b700907aa53d9209b8`
- Body SHA-256: `a94d1cce54a0b725bf1249fc3fe18824d0d3c3adf4a374d73900336c98c84e86`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
