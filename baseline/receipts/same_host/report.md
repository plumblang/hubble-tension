# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-e2e7a6b9436d04e77f132b8a23928c7cc59e5f918247908ba03c3a107debfaff`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `fc31f40150006d0bc3aa130f7eaf861a473d56cdaa0a1bbcfff5692f97ef87de`
- Inputs SHA-256: `bbd82cc1479f2f94c404a13467fe22c9ba9fa8d24e2eb0f2207fc4a5d7bfede9`
- Body SHA-256: `e723afdfa08c6276e79012741d70e38ae129a141f1b86c8c3acbb861a17b8066`

## Experiment `same_host`

Theory `baseline_lcdm`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `baseline_lcdm  declared_domain`
- unprobed `little_h, b, bc, M_B, delay`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_added_parameters`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=6, price=2
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=2  met
  - std.cosmology.same_host  free_parameters <= 4  actual=0  met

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
| `postulates` | 0 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=6, ontology=0]
