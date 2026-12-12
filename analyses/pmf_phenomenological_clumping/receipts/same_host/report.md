# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-2ff4ac754ad0900a162413ba294a3ee7131b14529b131b873880c74ceeddf0e3`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `1e9752beb67375ce87f91d2a8c1ed30fdb73e119a63e093d1db81e9d8225b462`
- Inputs SHA-256: `fcea9b485a41f80cc59861d28b243e73fefb6701600c495567d6d8b28a3665ee`
- Body SHA-256: `2e63e86d05a5fbf262f4592270f7d6fe9cfa1fa14c40ac0eab29c480db957051`

## Experiment `same_host`

Theory `pmf_phenomenological_clumping`.
Unfixed coordinates `M_B`, `b`, `cdm`, `clumping`, `delay`, `little_h`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `pmf_phenomenological_clumping  declared_domain`
- unprobed `little_h, b, cdm, clumping, M_B, delay`
- unused `M_B, b, cdm, clumping, delay, little_h`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `cdm  []`
- readers `clumping  []`
- readers `delay  []`
- readers `little_h  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=6, numeric_literals=11, dropped_assumptions=0, candidate_assumptions=11, price=17
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=17  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=6  exceeded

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
