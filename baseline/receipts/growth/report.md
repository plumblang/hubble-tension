# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-29098aeb7bef0fee805276e2e1bbfe89cca12c04d4c1a8b5749e2dbad9cd6079`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `d704afa01f1dca60075f43bfdab3410284a22f82393d622c045071a5f7078380`
- Inputs SHA-256: `a8851c99d48325cf2cdb9bafd85709c3d513c899869419fe2c41a91bae694bef`
- Body SHA-256: `03e49cdd186c18fa9552b90f3dbfe83bb0065d312d08712a0fb4f835a42decaf`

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
