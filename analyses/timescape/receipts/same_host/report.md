# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-8c422a1362ea0bf8e2ca488f68bb3e065f5ed32b0eddad6daf0a4683d715cbdc`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `c77d3b77d7ac4f8dfeae83dfb488f73c908e203b5249728798321c5114eae4f6`
- Inputs SHA-256: `de29db8127fe41d2e240a5ef62f45d74d7655fe1852202b6fa1d6e4dd8cd9655`
- Body SHA-256: `649a9db9de99d82bc41ca056ea1db17d8cf0c9a5aab9d80aa53a70a1516bec64`

## Experiment `same_host`

Theory `timescape`.
Unfixed coordinates `F`, `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `timescape  declared_domain`
- unprobed `F, M_B, H_bare, delay`
- unused `F, H_bare, M_B, delay`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `F  []`
- readers `H_bare  []`
- readers `M_B  []`
- readers `delay  []`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=7, ontology=1]
