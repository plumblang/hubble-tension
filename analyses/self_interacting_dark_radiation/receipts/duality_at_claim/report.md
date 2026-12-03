# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-0c5329b698202786895413347d089aec39a193d3087103c015ab59a721dc5fb8`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `f11485e267603893ae5e8c340b6a5b3a80550c87852dc8eab2aaba976f4e64c8`
- Inputs SHA-256: `b44dffaaee67446000c8b7b2c459acba246e53bfd4883dbd6abd3cb443e0401b`
- Body SHA-256: `c86ce055df9d4640ac72e2097e53a4e5e3dee3fb61c4390f5187837105c3e486`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=0, candidate_assumptions=1, price=11
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
