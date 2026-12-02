# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-378d1dffc6c9907977f54c9cb1300d70c97a64012bd8882d0f2d5da74e9f8024`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `1fe444649c172ca8c13bdd7d23fc690df2dc399c1930efc33285523e20140c29`
- Inputs SHA-256: `2f5b4bb67ebf70d21cf4e3f1db1c6ce377ba5a045176100129361d5cde4ab56e`
- Body SHA-256: `5db2c3ac7752ca63d0f11dd39b0e023f2f61395cfaaffd6f9522c80eec1ec1e2`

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

  - std.cosmology.hubble_companion_growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.hubble_companion_growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.hubble_companion_growth::shear_s8 COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
