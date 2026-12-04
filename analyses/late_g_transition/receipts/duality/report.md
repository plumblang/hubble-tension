# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-5e8274a50a89d2e226847a3c80dc9e22c13dbfe2a26bfb29c61a0c568a19bd68`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `23caaa2f513dc5833d5b2e28d4ba70c9769c8252eda67b37fdd0a7f2b7f99f4b`
- Inputs SHA-256: `3b205afdc5c699968fae749c8ca69ee83543747b40dff87b9caa6b01292008b1`
- Body SHA-256: `9ac7dcec0fab086b843c0fed1f6e247d68d62597e59444a3e69972d4753142e0`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
