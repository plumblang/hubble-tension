# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-5ba98a81cdc8e6fa93f89cca7ef8565001e7874b3d18bc114139eb9cf55b4528`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `71cfb2c000249b3f2196c6e48dcda8c6dc279e9a414a0dd16a1c6638c3ffd3f3`
- Inputs SHA-256: `64d18480e63e762ee6d7ea3c833e541590f6137d6ca1bd30798822ebf48b6670`
- Body SHA-256: `cae57e77f55663597693265470f45be429ea35a5ffc837c71e2d0cd92b87a7e5`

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

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
