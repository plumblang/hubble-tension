# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-659f92bf29dac8aab0bfc606463ce25f63e10df03ca6a43de2c309b552e65ac0`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `71cfb2c000249b3f2196c6e48dcda8c6dc279e9a414a0dd16a1c6638c3ffd3f3`
- Inputs SHA-256: `64d18480e63e762ee6d7ea3c833e541590f6137d6ca1bd30798822ebf48b6670`
- Body SHA-256: `6bbe4c2e5ca90d883bfad7cdf216c420b0cd2f0ded2353235bc8c2f26cc3bf79`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
