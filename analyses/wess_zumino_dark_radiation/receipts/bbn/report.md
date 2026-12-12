# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-acf5f70176d9864cab04537878d8df0505f38946f3dba8198493dbe6f2161d0e`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `720145b905e01e93657d96c63a9da08dda689185cb4d53b5a2dfe5aa43c156b0`
- Inputs SHA-256: `81801ab1dfec67c0cffc6032ab66907800f19fd2c4ea2e71a1b6b776ff4477ba`
- Body SHA-256: `ea906b389bf74e1def6143b22ba0bb539ab2cfe31563399d59d50502b00c9533`

## Experiment `bbn`

Theory `wess_zumino_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `wess_zumino_dark_radiation  declared_domain`
- profiled `b in [0.0214, 0.0234]`
- unprobed `little_h, bc, M_B, delay, n_ir, log_zt`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 14/625`
- unused `log_zt, n_ir`
- premises `open=1`
- baseline `flat_lcdm_background  no_active_readers`
- readers `log_zt  []`
- readers `n_ir  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Study admission `rejected`
  - std.cosmology.bbn  price <= 12  actual=28  exceeded
  - std.cosmology.bbn  free_parameters <= 4  actual=3  met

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

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=6, ontology=2]
