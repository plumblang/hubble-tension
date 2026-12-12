# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-53f9ba9b1147055868b17b506a40ea80d9a322c5815e5803679d819e4ec67594`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `0558b38cca4c2ae70d6d1bf13cde140188498c2758e12a32d97c543581058309`
- Inputs SHA-256: `e7ab8b582a9686bbb1e2778df1f560beb6298de02c24e669823787baf65f2157`
- Body SHA-256: `69225ec717af78c655fb0e7175e9dffe370bd8f32053e31d825eae9310e65b60`

## Experiment `same_host`

Theory `wess_zumino_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `wess_zumino_dark_radiation  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, n_ir, log_zt`
- unused `log_zt, n_ir`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `log_zt  []`
- readers `n_ir  []`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=8, ontology=2]
