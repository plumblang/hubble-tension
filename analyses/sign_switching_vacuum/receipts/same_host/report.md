# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-dfc3716eae450dd201e42a1a4779e69c35a6246fcab927123de39772524620c5`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `6b739fbb3052c49872d8bb6e6149722db821e56d550057124e9fc77820adee9c`
- Inputs SHA-256: `ea2fbf3c9d92f6a0674056b92b0535c2ea19a87059a3b77a80c3455f9b870ab3`
- Body SHA-256: `3b506dab7147df420db810e171a533e4a9d29285304c82bf94c137e99d7f9256`

## Experiment `same_host`

Theory `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_coordinate`, `zt`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `sign_switching_vacuum  declared_domain`
- unprobed `little_h, b, cdm, mass_coordinate, zt, M_B, delay`
- unused `M_B, b, cdm, delay, little_h, mass_coordinate, zt`
- premises `open=2`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `cdm  []`
- readers `delay  []`
- readers `little_h  []`
- readers `mass_coordinate  []`
- readers `zt  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=7, numeric_literals=97, dropped_assumptions=0, candidate_assumptions=11, price=104
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=104  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=7  exceeded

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
