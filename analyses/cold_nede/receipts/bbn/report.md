# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-8356935936145406f23f2d445e26103a413950ba88b43245c26df10c0f624dfe`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `d0cc0fa91c72f911df65c124a4f98d69e3771abb66297e29a6cde9d2845e32b0`
- Inputs SHA-256: `abf6d82cc2ef36ea9c1a460d3b6f5212dba234a019942dd2d6bb378ec0c13c22`
- Body SHA-256: `a5084af3720562f997348f10cb5190846c00fb37eb665f81aa9ee10f5e268ecd`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 3 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
