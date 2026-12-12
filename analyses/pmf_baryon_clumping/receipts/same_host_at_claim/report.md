# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-6ac60c2bd9340284124c54aed336d6595a2ff2d484202d6d6416924653f845a8`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `97829ae5591136952e920d1f13d8a52fda816710238a65795c703709b5c5dbb4`
- Inputs SHA-256: `94fc30654e603f900aad8c3ee7d8f040be9f04d2d3c45c996945faa1d3483bce`
- Body SHA-256: `32b4c6392a2d88bcf494093270f77133e8db83208f111989769a721bc119a60f`

## Experiment `same_host_at_claim`

Theory `pmf_baryon_clumping`.
Published fit `jedamzik_pmf_shoes_medians`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `pmf_baryon_clumping  fixed_slice`
- fixed `b = 0.02279`
- fixed `bc = 0.14199`
- fixed `little_h = 0.6993`
- fixed `pmf = 9.6e-16 T`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 2279/100000`
- verified `bc = 14199/100000`
- verified `little_h = 6993/10000`
- verified `pmf = 3/3125000000000000 T`
- unused `pmf`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `pmf  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=31, dropped_assumptions=0, candidate_assumptions=8, price=32
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=32  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=1  met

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
