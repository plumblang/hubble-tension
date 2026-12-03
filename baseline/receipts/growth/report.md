# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-cac7fe41d242ad165cf063f467828cd135094bcbc6264062d286b886038f24ae`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `122a50651ec23cb2f1cd83c1443d1b0c384116e416b2c8856028d761c8007cf6`
- Inputs SHA-256: `4d260f878375ca528de5d8e944addb43c69ce50ce80ba6002027663f1678c652`
- Body SHA-256: `8d460e49b3d6fc79e65267fb5c063ab709333a08d54c2ea5bfd436a1213ccaab`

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
