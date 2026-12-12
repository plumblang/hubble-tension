# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b4b99befec3fcfa1bd7e4ace033a9c3741aa6beff08013f5fe76be1fada45aac`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5b2738c8b04c8881b1cb5cce100e69462d74c6a883e4c6d8368b0bf9b2b112e2`
- Inputs SHA-256: `40f80a1a6df23c18b12d7e8d7e41b423980fdfb0e0a6f0c8dd2551a433bfe45e`
- Body SHA-256: `583a677c28101540ecb43d3a7f24c88a183eaf09cd6d5e8570aee857795740bc`

## Experiment `same_host`

Theory `late_w0wa_prior`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `late_w0wa_prior  declared_domain`
- unprobed `little_h, b, M_B, delay, w0, wa_fraction, cdm`
- unused `M_B, b, cdm, delay, little_h, w0, wa_fraction`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `cdm  []`
- readers `delay  []`
- readers `little_h  []`
- readers `w0  []`
- readers `wa_fraction  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=12, price=17
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=17  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=7  exceeded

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
