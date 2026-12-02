# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-375a59e66abcf4f00d244e467efe3160d1ad3c576969b8a9bafcdb39d2e80220`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `d705cd540d91860121e48e904fc6918cf71ef3ebec77991a2bef25c150299e83`
- Inputs SHA-256: `d2ae1d16290c289bfd7c350ec19feabdd6a09fad37b144c412c434a71c2a66f1`
- Body SHA-256: `0c879587fcf886cdf6dd68478fd63ea04e8dfaff6e1856e6b4199781fddbc72e`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=1, candidate_assumptions=3, price=21
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=245434163786949640075288986483194553647/42535295865117307932921825928971026432 dimensionless (~5.770129))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=6, ontology=1]
