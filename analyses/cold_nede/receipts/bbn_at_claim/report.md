# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-f224e4bd57bf24b337f4717f810b559d0ab3dfbe5c4e6b6a48da606361d1221a`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `c0430fc1b80c1283ec0b77d9c6d58fca35feddfa7db97dcd58c6ff4533088757`
- Inputs SHA-256: `e6db307f51789156b19bba0937afc71324ff7089056c808690420cc0a011c994`
- Body SHA-256: `62d5556ba91fb6ea2562a9bd8e1c902c78ebe1a076d7581441a5bc931f8f96cd`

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
