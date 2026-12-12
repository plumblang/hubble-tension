# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-52e8ce7fc3b93b57e4d7279fce87d2880b2452bfea970d0b8665e344ae051e8c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8f2c8379328ab33b83628e1e7c7673e94e80e5bc67fe42a43de20cc4a8de9e21`
- Inputs SHA-256: `d1198bcef2a47fe5dc67b2b7e8bfb1b77a5ea968a0f926f9241072692ec6aae5`
- Body SHA-256: `7e9d49379602dc57c4b3cb34bfc94e7affa841f55c3d1ab36b20cd6097210ce3`

## Experiment `same_host_at_claim`

Theory `late_w0wa_at_claim`.
Published fit `desi_cpl`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `late_w0wa_at_claim  declared_domain`
- singletons `b = 0.02223616255`
- singletons `bc = 0.14127932985`
- singletons `little_h = 0.6751241299`
- singletons `w0 = -0.841069645`
- singletons `wa = -0.6038280614`
- unprobed `M_B, delay`
- unused `M_B, delay`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `delay  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=23, price=19
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=19  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=2  met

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
| `empirical_floor` | 7 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=10, ontology=2]
