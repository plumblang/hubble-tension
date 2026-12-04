# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-beef1a8d5f3ae5aeb1f1177b6ffe95d0adff9fe68f34ac3b9bd749d78b429670`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `c041bb77ec09c8a0972d2f97a2f83d0b1f51626d8b373344c842b90b88e6b98b`
- Inputs SHA-256: `b466ce2ba9b6bb65194bdc113bd5cf2ee49a8eb6d8fde18b00826e9e239af261`
- Body SHA-256: `7c8090e79f56fc0406540d67d4d543c9ccd3908019e0195e81d7379137cd9df1`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=3]
