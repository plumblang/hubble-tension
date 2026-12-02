# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-aefd962bc6532b59a983b576b28022671e57302e422937fe46d8c5825ec1fcff`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `a96791cb2ea1c0cb3a02b5c1cc7e7aff76e064061fd3753c954fa06eb89026e2`
- Inputs SHA-256: `2416d561965fa6198f4be597220f93669e97883f52c18b8440555f6e7b81fa03`
- Body SHA-256: `c1a0ee81a51b36a48bb3052ef5480260457d8e1e463d77d232d4d9a0bb97041f`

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
