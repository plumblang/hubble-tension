# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-e12d9c8d3750e2b946b8e3b28b9c51845a6296e6b3121d1bd71c1d24191808a6`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `8c2ba5f0a40fd64a2fd3f5afde649f1b81029b1c227b71ee0b80e013989e0031`
- Inputs SHA-256: `f078819d328724a8872e2a92b7c0f884ecbc0fd2bf95a967faf84efcdcf69ac8`
- Body SHA-256: `2983e9443492659eb4ab50e59dd22e625d51fd75460e4eec3e8d98009c2b990b`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=310566841727125679501542008962208578134760478784/4768793610620555372543954043571126076935072302225 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=17634191965229692871365483799060757881/2658455991569831745807614120560689152 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
