# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-eafa434fbc41bf1926464c3d26be9c70114c8ec5ef236e046c0338d9221af418`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `e9356387bde2b74014cb2ddaa78c642b82ecdb0fe1fbd913042faabb32180abd`
- Inputs SHA-256: `bfd271e9b75266e9ccf52b5e2723d406b135d88fa9fc0aceaf0a1e356164cf57`
- Body SHA-256: `40a727db189e9b2b47749b424555982cfd274f4cce299436089a0083d08678fb`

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
