# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-959c747e639e1b3bd3dc3c52ac09efc2ba8f724161b2dbf6f2f2c2f2b93723dc`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `fcc31c679ab4df3dcc7c5030eb352ce442b5a9b7755763def259ebbd82256077`
- Inputs SHA-256: `38413e6e724db25a30a057df161ac2004ca9af3d641398c6d3954cf05efd4112`
- Body SHA-256: `2e8b9e042c006c137dfebe52279fcc45dbf8de19235bc3f156341b9071c82fe2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
