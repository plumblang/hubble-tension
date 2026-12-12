# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-c654b6bbcda49ef67b461d8aea9c24eafc742ac192c27302d29ea645bb847485`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `fd95ed32e8de6f2c7a695d04412a80ab86e6212a4e15f0608431bc3de91410fe`
- Inputs SHA-256: `11e482853c122a43068dc89fb896e8cad60e40c87027fb7185b9cd5687965f6f`
- Body SHA-256: `e57a322315de4bacea2eef4ec146966d51082e87916c2612f22913473a88ad6d`

## Experiment `same_host_at_claim`

Theory `early_dark_energy`.
Published fit `jhaveri`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `early_dark_energy  fixed_slice`
- fixed `b = 0.022606`
- fixed `bc = 0.149966`
- fixed `f_c = 0.09`
- fixed `little_h = 0.7087`
- fixed `log_zc = 3.54`
- fixed `theta_i = 2.76`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 11303/500000`
- verified `bc = 74983/500000`
- verified `f_c = 9/100`
- verified `little_h = 7087/10000`
- verified `log_zc = 177/50`
- verified `theta_i = 69/25`
- unused `f_c, log_zc, theta_i`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `f_c  []`
- readers `log_zc  []`
- readers `theta_i  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=12, price=13
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=13  exceeded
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
| `tested_domain` | 6 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=13, ontology=1]
