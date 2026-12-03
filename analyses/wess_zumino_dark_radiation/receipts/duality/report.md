# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-6d7102f16e582cd0b2335e0de8b1ca83a19fbe0a729955b8a4f2f033c8b4dbb2`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `b02caaeb520319680ed74986dc01f886a814c05133d72ad5abf6e748b432a115`
- Inputs SHA-256: `59f66a93a0c6d0c250e18279083879192bd49a99696f56bff135f625f2d02a74`
- Body SHA-256: `f75dd392a477988850b92c0cb41a7ccfd110f13fd513020058cd4cc8a75f64fe`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=0, candidate_assumptions=2, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=3]
