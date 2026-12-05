# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-a82db0439398b5730360b7bf2f422d9f2bf3b5bb0e15141cc37077e38235763d`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `8c2ba5f0a40fd64a2fd3f5afde649f1b81029b1c227b71ee0b80e013989e0031`
- Inputs SHA-256: `f078819d328724a8872e2a92b7c0f884ecbc0fd2bf95a967faf84efcdcf69ac8`
- Body SHA-256: `2af18e8d9ca29b3c12cc57f4f968e9d9ae3d55245769efc3d7b7a269488b4048`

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

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=564294142887350171883695481569944252191/85070591730234615865843651857942052864 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
