# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-3adb085c21f2b5c7d483cb27f5f3a63bbc59c33bc855c2a32633bd0d26ed1c46`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `ed43c90cb8b6c531a93130055828a0ddcdb7b89956e52eed508028901c6b62f3`
- Inputs SHA-256: `733f2d613fc7bf40bf0693cd5804bd8de8ae489b3a764fb173a1f2c57793815d`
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
