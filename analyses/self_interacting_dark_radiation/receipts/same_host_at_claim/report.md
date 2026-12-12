# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-ee2aaa88f8b3b6f65b2585d8cb08427621f7d2bd5b10ad2865d6c8449ef2a06c`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `be5468ffbf93727d8f775a86a6bcabb238c923a6a9baf8b1880517339841275b`
- Inputs SHA-256: `b5a5bfa0a698bd1826026851428e7ec69cd00961b8f713170e386823dcfc6808`
- Body SHA-256: `f62350072c15ef3457c83145c2563601ee978980e7c1102d8ec4ab4152796c9a`

## Experiment `same_host_at_claim`

Theory `self_interacting_dark_radiation`.
Published fit `act_sidr`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `self_interacting_dark_radiation  fixed_slice`
- fixed `b = 0.02259426168`
- fixed `cdm = 0.1181630366`
- fixed `fluid_neff = 0.02281103436`
- fixed `little_h = 0.684357927`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 282428271/12500000000`
- verified `cdm = 590815183/5000000000`
- verified `fluid_neff = 570275859/25000000000`
- verified `little_h = 684357927/1000000000`
- unused `cdm, fluid_neff`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `cdm  []`
- readers `fluid_neff  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=14, price=10
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=10  met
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
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 4 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=11, ontology=1]
