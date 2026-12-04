# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-e2e946d7a4ba84b2497a289da338d4a6d6b702e256b88109d3068d0a29c968dd`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `abc74474a30dd0d910a3e79b3b9614ab7bf463f3cf84a9a8012c01b51fed50cb`
- Inputs SHA-256: `967bc7c4bc91b5cc47238d4648f95444904772bb2e88dabc3256ccc1b9995179`
- Body SHA-256: `6a2e645059507b977cae3491b0caa8f5d87c6119d46fe4a862dd2ec2f14891cf`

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
