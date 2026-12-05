# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-bc0dd487a5efcfb226ba2d5beaf08159eeb0bb5d1932c0cf823e1c60239bfeeb`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `b1457b282ba49f7a889946391c84b47acc48bb080667acbad2adeff0e6a7df77`
- Inputs SHA-256: `edb0d57fd8812028a2e08ea8340a8408d3105838415718e63205045eed594af3`
- Body SHA-256: `30c1b87568497e3a66f124755ede44ffab6e321967192fc50631d47b40475dfe`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
