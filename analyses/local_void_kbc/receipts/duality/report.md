# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-a35e33ea294f16e267f750cb2c5cb9c0414bc86ed3064f8cbfd751aaca7673a7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `adc454fcfaea8a5bd446edc2f540e0d7fde1e573b9071911b5ce31840c977723`
- Inputs SHA-256: `f5edc3b046075364b3a240107337904fdf42a7980a3fc82140da37a4818c985f`
- Body SHA-256: `f2b9ce0f706060f15129e32d41afe10dc031bc418117d825a37e125c312f33b6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
