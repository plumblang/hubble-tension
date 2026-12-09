# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-40fb28582d02863ecf37f2f41e71ee87469b012bf06677bddb9196b9103ca282`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `7439ab0ce5db60119c6986863789d47bdc2c68ab3328a2adbe5d888f1beffab1`
- Inputs SHA-256: `c127acc1e7be7f268c590b37cba072756277f222a5684dc6309242061a2c7832`
- Body SHA-256: `7b305e2f5fb10fd9314d0d6078cd26e838ba137ab9013e5e8ad68c11d859df67`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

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
| `tested_domain` | 15 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=464144877595969240508332691035020439811/85070591730234615865843651857942052864 dimensionless (~5.455997))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=490868327573899280150577972966389107295/85070591730234615865843651857942052864 dimensionless (~5.770129))  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=10, ontology=1]
