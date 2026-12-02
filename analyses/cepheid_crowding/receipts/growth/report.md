# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-d35eef353a93e3366de0639bbe022492718dd7f60a90b2a46ce66b31fd40ea4d`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `5abda4dd183c1f55bf19b6d3167b3ead29f8a43a8909dff0fcaed1cedcea4569`
- Inputs SHA-256: `709d639bbfd01855e543bdc699562000264d819816b2418f4b39f898e7abb706`
- Body SHA-256: `0887aeb6bb50d6dab25187754787f5f6713f0d64a6aafdbff6c09a1919947379`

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
