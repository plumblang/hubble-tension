# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-89055006eb08f2acb9907565e21dd3d0abbe9cba2f92427d0f005dd6516b1a0f`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `5ce573b91719cc34f97ccbf0366d0e7c75c926f346cc9ef21544a321793e2edd`
- Inputs SHA-256: `b09ad104a982a1c6218fefebaa35d03411793d8ab67d8175b6daee0b95e9c0d6`
- Body SHA-256: `9bad1707c8b3d56961fc160281c4d16cd774b6f75d0cbd3926b307dae86f1dcf`

## Experiment `bbn_at_claim`

Theory `wess_zumino_dark_radiation`.
Published fit `aloni_wzdr_d_plus`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `wess_zumino_dark_radiation  fixed_slice`
- fixed `b = 0.022718`
- fixed `bc = 0.151518`
- fixed `little_h = 0.714`
- fixed `log_zt = 4.27`
- fixed `n_ir = 0.59`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 11359/500000`
- verified `bc = 75759/500000`
- verified `little_h = 357/500`
- verified `log_zt = 427/100`
- verified `n_ir = 59/100`
- unused `log_zt, n_ir`
- premises `open=1`
- baseline `flat_lcdm_background  no_active_readers`
- readers `log_zt  []`
- readers `n_ir  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 15 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=276405607921164368768533512251398380509/340282366920938463463374607431768211456 dimensionless (~0.812283))  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=743729216841257481735359703527339322839/680564733841876926926749214863536422912 dimensionless (~1.092812))  by consistency_graph  [assumptions=21, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=190918000998928744198292679024542561821/680564733841876926926749214863536422912 dimensionless (~0.280529))  by consistency_graph  [assumptions=10, ontology=2]
