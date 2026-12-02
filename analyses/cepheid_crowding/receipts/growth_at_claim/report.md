# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-ed16f6336c4856019a97519e05b0c1d50db38c4b9d226ac537217446141f24c2`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `908e431cf4b5950e9273d1e139375858976a67cac12beacf645dbf7d542573d2`
- Inputs SHA-256: `017e33328656ebafd890ebe66d1c4397be1b42d4852735e22864ae58f4274156`
- Body SHA-256: `a08f2687c55418c6a1c9262b0de8ecef4e419005a56308cce27f24b31738c466`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
