# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-22fca81fa117d1e871667b4e263608b21a6ce5654901e9f7b47347703e4b12e7`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `b56542d189881c2b0e38c05f40de21c24eafd9d1a1a0a3156190501d96c0fee2`
- Inputs SHA-256: `7a255733ad9fcbb037afdd57ad5a11c47ef4158780569b655dd4b02149a768a8`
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
