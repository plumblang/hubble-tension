# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-cb72b673baac9b55276db195a338be93e7cfad2af8a40502604792492f60f2da`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `c6bfdbc1d9f9a3ce5460001aa6dd77f4dfdb6fcf3ce475cd3de32be877a8d41f`
- Inputs SHA-256: `8a267b35a1cdd05390913cdfc11739210f4e8c9af09ddd968df04c4bda0228d9`
- Body SHA-256: `7186d039ec2fe85aae9af582edd030a10e5e11eae5554b1b66e362b8169bcce6`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0
- Unused Parameters: M_B, b, delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.hubble_companion_growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.hubble_companion_growth::shear_s8 COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
