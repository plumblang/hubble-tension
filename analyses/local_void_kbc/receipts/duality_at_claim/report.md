# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-fa25f1081fc51a5d4d66128be37ef5bbccae94d2071c19d7dd865a055e81e7c7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `ed43c90cb8b6c531a93130055828a0ddcdb7b89956e52eed508028901c6b62f3`
- Inputs SHA-256: `7e4e8ec9b6cf8a96f39d53071fc44d9bb71775b5a654730e14435ff2cbd2663a`
- Body SHA-256: `ee751271e339acea54841ca970e09c1d4c86a9bbd2bcd56b5e1160fa3c3186ef`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
