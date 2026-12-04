# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-387daba355206a9d62a3fc1693ab9b9b7e0b444c7062bfa3abf8f29fb2267d69`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `25a1f99216010cec81708dc3637ac749d016600478ed30e558214fa06eb8a921`
- Inputs SHA-256: `7f0cbfb837f88bc9b796ee7f5a9318e01d9c3f45bf1ab546db61950e02ab97d9`
- Body SHA-256: `bd9c5216cb0fea6647d7a3524245799c02cbe50b3d91a4eec75eba48511984a1`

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

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=16, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
