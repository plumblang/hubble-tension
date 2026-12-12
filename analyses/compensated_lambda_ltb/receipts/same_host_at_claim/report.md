# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-030148ca44b952fe0343d9bd4a5c4f5367997654afa17d0889ed15ff8963f574`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `4c3d0c001edf485a53e24f8befdf39f4eaee855626af33d3ff4ded79c692efe2`
- Inputs SHA-256: `9436f0a85d12df774242d7c8e3c2ae6431898dc70929fe3ce839acd9a7d46abc`
- Body SHA-256: `6f0ed7c707a0aa0b5a1397d037b42586342ebd8a615f8d1a17535c1c51ebb453`

## Experiment `same_host_at_claim`

Theory `compensated_lambda_ltb_at_claim`.
Published fit `camarena_p3`.
Unfixed coordinates `M_B`, `b`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `compensated_lambda_ltb_at_claim  declared_domain`
- singletons `boundary_redshift = 0.1501731157`
- singletons `central_contrast = -0.0439483394`
- singletons `little_h = 0.684`
- unprobed `b, M_B, delay`
- unused `M_B, b, delay`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `delay  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=21, dropped_assumptions=0, candidate_assumptions=14, price=24
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=24  exceeded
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
