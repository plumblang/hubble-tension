# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-aad3cc148387b4e7037c3df34ba78a835a67fbbb6f52faa5b1424da1ece9f47d`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `b02caaeb520319680ed74986dc01f886a814c05133d72ad5abf6e748b432a115`
- Inputs SHA-256: `836bcb160c0e705fffa1de66aad62552b1c7b5796aaaf6d63dc71b06d35da221`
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
