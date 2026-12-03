# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-8f303ed0c34c706f9cc97fc303b7335b0850e61279e756351e672e6f008e0693`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `0ee5826118bad40023225883208bc3a60ebd1728e8a8c2ac2552f3e8977a85c7`
- Inputs SHA-256: `a2d6a25b7532e8e4cbe2900be84a6064f9e305f034ab8340839f3bcee2e7be74`
- Body SHA-256: `8250ce0ad00e9fb74d8cdaa4bd5898d8bea948613a0dc73b8cc6fe149e3533e9`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
