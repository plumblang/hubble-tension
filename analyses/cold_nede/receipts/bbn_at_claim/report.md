# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-9e8e5bb5fcdd94c360f6d70993a5e6b2e50171419bb4e7b7cd53cd91b74563da`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `ad25d6b84527975ff536a252635d44401c99d6f9d6346235657a97fea6307de4`
- Inputs SHA-256: `7c4869ef037fdc0470bef7ffae4d7a230eb2dd6947069d6fe834d922b6959d2d`
- Body SHA-256: `d8905c1331d1bdc53d239529803006cd1bd76f47adfa54c47a7da3753ea2a845`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=3, price=18
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=245434163786949640075288986483194553647/42535295865117307932921825928971026432 dimensionless (~5.770129))  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=10, ontology=1]
