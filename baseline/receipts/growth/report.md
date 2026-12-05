# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-22b7fe572ac5ba7939f43cf0488b6fc011fb496f81b713c783e565bcf1a614a7`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `d362a8642dd23d4c7853acd5d875a4cf8e979dbb2ec3180ef65a5f9d8bf74ad5`
- Inputs SHA-256: `093eeb871fd9e32a125218a0b9a6108a4a407a9919ad6638a6e1ec782215b963`
- Body SHA-256: `7204e34deb8d267a5cd8ba82447678bce6159c64ecd44b8e73740f233fb3fd7b`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
