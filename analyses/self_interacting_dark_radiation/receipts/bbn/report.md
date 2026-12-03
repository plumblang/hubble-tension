# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-a56e9c31c5a26d7cf1d89234cf9665ddf0cc617498e101a2b12267fb941bd839`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `b56542d189881c2b0e38c05f40de21c24eafd9d1a1a0a3156190501d96c0fee2`
- Inputs SHA-256: `2883b8a493a6180798810085b4384cb68626f3d04b76d98278ac686c789792a5`
- Body SHA-256: `576564f8efe65c504000784a34e47f4ae0c298c687c606ed4916ee2443373d8c`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=4, price=11

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=310566841727125679501542008962208578134760478784/4768793610620555372543954043571126076935072302225 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=17634191965229692871365483799060757881/2658455991569831745807614120560689152 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
