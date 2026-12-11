# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-8e5d969557b600969574ed87818c6b54e7706a1b048704271453c06a59ef7cda`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `28344ee4da4601f31669da9cb3385ae79ae83bf11d2279ac8b744866870709d4`
- Inputs SHA-256: `fd622b2f7014bb1c7648dce524a94c6b2b52f4dd8798a486088c844018523a61`
- Body SHA-256: `5f7d4bd867a9064db2805a78dcd372f89e44444d373cb2772f187f7fe79d8f0a`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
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
| `postulates` | 2 |
| `empirical_floor` | 3 |
| `open_premises` | 1 |
| `tested_domain` | 3 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
