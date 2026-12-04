# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-3c155e037bbc77065121b7d15e3222eb3f1f44f15ce706aed4e86a55fa9b5e07`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `d362a8642dd23d4c7853acd5d875a4cf8e979dbb2ec3180ef65a5f9d8bf74ad5`
- Inputs SHA-256: `093eeb871fd9e32a125218a0b9a6108a4a407a9919ad6638a6e1ec782215b963`
- Body SHA-256: `86b1ee6c7a18ef727f162d5d75698ba2ed354f524b5119ffb50cf91d7a5bfa9a`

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

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
