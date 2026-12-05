# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-1e631d77987083a4d1f71f1f2d5e7b66a94ca9c0e2848ebad0e9e39438430ba8`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `65867137fd293926c4e1daaa8b92036865bc42dcaa685d35fd6172b21e1373e3`
- Inputs SHA-256: `69cb550b59a8665709ca0aebbd9179eeeff75647d4659e1fa1f677da8dc15a92`
- Body SHA-256: `36a55b0435e8ba0f221c9c45126caa47dd283b3d532c79e4d04e18eea6d9e36e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
