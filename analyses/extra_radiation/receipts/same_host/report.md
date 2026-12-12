# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-551f85db9260e0c2f191d80464168ef989993d513b2889aff9fa8799cd45e98f`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `64fae52dd0eb923d1c3ace187acf6617594f5a23bef418b243a869154ca8a00b`
- Inputs SHA-256: `fa62b00953eeae305c7e1a9d5572a48d1a0a383b0cd8cc38d9eb30566b2466f8`
- Body SHA-256: `21e97896a12382772a8f6a972dcfcba4e317e5574c3adc61b1c2f29f13944e06`

## Experiment `same_host`

Theory `extra_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `neff`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `extra_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, neff, cdm`
- unused `cdm, neff`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `cdm  []`
- readers `neff  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=13, price=9
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=9  met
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
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=7, ontology=1]
