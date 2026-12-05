# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-804cd15379dec3c6d4a9c4f1271281f9bebc390b535e33ef7ad1d9ef46fdc93a`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `25a1f99216010cec81708dc3637ac749d016600478ed30e558214fa06eb8a921`
- Inputs SHA-256: `7f0cbfb837f88bc9b796ee7f5a9318e01d9c3f45bf1ab546db61950e02ab97d9`
- Body SHA-256: `bb28767c70e2e25dcc552dc2ea7ca9ae8f8074d84919969f0743d5a6148eaa6a`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=4
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  [assumptions=16, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
