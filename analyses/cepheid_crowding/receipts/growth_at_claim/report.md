# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-f45051ac939d9791d97277c15540449d9d724b064c8aec2338ad75447e6ee880`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `a6b39305ff7dff0beb4669d1d837e6c1d6224c3568041715e4b511a8a5201c0c`
- Inputs SHA-256: `f7e97eaf9261c6222364f9a4cb71812e137fc91bf7add322b8a8081508ff56b1`
- Body SHA-256: `55cdc51dac594102ddb8e94492775a617133659d1335e3adc2220eb1683b16e1`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=16, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
