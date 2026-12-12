# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-76113cd91314ba6054a2128ac7931ac002f54fcca9f2550c376a4428fd9b33d0`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `f4d6f42b1236c5a57ca7c9998b75d32fa65bb2618f9921465428deaa19a2606f`
- Inputs SHA-256: `d432aef9d34f8fed7e06e51d65b96fb1d14d7eb6f431cf61e2e7b30dd6db410a`
- Body SHA-256: `b27d4bcedf8bb8ab46cc70de43a46725d4a6c4fba9352e32daba114d35b198f7`

## Experiment `same_host_at_claim`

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
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 11359/500000`
- verified `bc = 75759/500000`
- verified `little_h = 357/500`
- verified `log_zt = 427/100`
- verified `n_ir = 59/100`
- unused `log_zt, n_ir`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `log_zt  []`
- readers `n_ir  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=0, candidate_assumptions=15, price=26
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=26  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=3  met

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 5 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=13, ontology=2]
