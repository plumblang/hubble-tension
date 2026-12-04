# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-81329f012600b9a38ae21d74036ab07acb24d0e288dde0c1482b7bb302295221`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `3df03689722b5aa6fad001e19f2efb8831ffa4df0915848c047cb32de104d2e2`
- Inputs SHA-256: `bc96385de109f6aa2ea775af86430c983b1f6953d2f149be7fd9b4664f83765f`
- Body SHA-256: `2ecd3524142575cd451b3936836d22acd17a747485d322c6c8cd196a95c688f7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=12, ontology=3]
