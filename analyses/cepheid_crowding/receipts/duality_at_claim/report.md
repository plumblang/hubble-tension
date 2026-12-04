# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-8369ec6c0ad5e32c37f83dd27d60d1f0fdd8a56336b3ad90e530d64effebf641`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `070e25dfb4e2f6212b651353d87c8bfda884fb3223e58ca659e53bb0a8016db7`
- Inputs SHA-256: `d954c3cd40264bd28499345056a11c6f59623764c6ee25f9099d17c9ea391fa0`
- Body SHA-256: `4b1efa83cb96ff1c58dc70acc3381e4763dc5009edf4405aea2660422f8e6b53`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=3, price=5
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
