# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-1cd879920ddfbb5232e862ca57fd0d3fcee0bd2cd8c975bfb58c9896c245246c`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `59d59d958ba5d41f01e30d89860eccd5f511533c12200d1ad8ac9d44be24bd58`
- Inputs SHA-256: `2fde9528779a47440d82fc39bfdcc74007114f8ce5a82017c9dba090442d1e49`
- Body SHA-256: `66f210f18d136ce887f8b8f6c0384f180727576657dbfd524a99e4107af7df33`

## Experiment `same_host_at_claim`

Theory `timescape`.
Published fit `lane_timescape`.
Unfixed coordinates `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `timescape  fixed_slice`
- fixed `F = 0.675`
- unprobed `M_B, H_bare, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `F = 27/40`
- unused `F, H_bare, M_B, delay`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `F  []`
- readers `H_bare  []`
- readers `M_B  []`
- readers `delay  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=0, candidate_assumptions=6, price=25
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=25  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=4  met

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
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 1 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=8, ontology=1]
