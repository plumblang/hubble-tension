# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-b45fdbab39a50b46c59bca7aec7be1096c483548d388f9e9a0117c598e4d64a7`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `bb661578ed653be390bd30ec6b4d0ced32328e2402c03d2c49459b2e5c68cef0`
- Inputs SHA-256: `bec841bcdbf974342b65a910356dc58979194b3ba21c7b59ad376af35b55c233`
- Body SHA-256: `77e8fa65999ab81975b1f6ac939a4f159fd55bdbffd1b110640a9cd673de83a9`

## Experiment `same_host_at_claim`

Theory `sign_switching_vacuum_at_claim`.
Published fit `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `sign_switching_vacuum_at_claim  declared_domain`
- singletons `b = 0.02238001`
- singletons `cdm = 0.1190285`
- singletons `little_h = 0.6882524`
- singletons `mass_coordinate = 0.003143434 eV`
- singletons `zt = 3.447022`
- unprobed `M_B, delay`
- unused `M_B, delay`
- premises `open=2`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `delay  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=2, numeric_literals=99, dropped_assumptions=0, candidate_assumptions=23, price=101
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=101  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=2  met

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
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
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.cand.thermal_neutrinos`, `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=9, ontology=2]
