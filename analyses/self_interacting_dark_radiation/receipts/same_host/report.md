# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-6ab5c3030aa5aa62189b0d81dc48b1948ba4910e4508bbd86d53c5710d6a584d`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `405758f938126d197008cf280f57d9f271029d879b28e266983d97d736ec8b35`
- Inputs SHA-256: `193f7e69c365f2a6717a63f11a62bf6ee7e6549eb03f11cf74d22a4b74cfc729`
- Body SHA-256: `3e537eeca118f196df4f28fd79e3ecd96fd5096e4791758f4e70178e5d4a57dd`

## Experiment `same_host`

Theory `self_interacting_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `fluid_neff`, `little_h`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `self_interacting_dark_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, fluid_neff, cdm`
- unused `cdm, fluid_neff`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `cdm  []`
- readers `fluid_neff  []`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=7, ontology=1]
