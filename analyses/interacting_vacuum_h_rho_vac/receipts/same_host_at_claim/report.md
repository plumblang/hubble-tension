# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-5c9e6a84baebf7b08d8ced5915838f5c0b80a9a5e1f36478e06d564f2cb41297`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `e1d5764a70cfc1d3b3996fa02cfb98c5146f7b4a2eb54d79d6e809a69f510268`
- Inputs SHA-256: `f94860927a9c83e6cd710c7b5e6e23a181f86163b96c406d0a04a746320f5708`
- Body SHA-256: `d1220992a8f8ee9bc31477e5363c33c2fa298526dfffcf57266e7b829a449a85`

## Experiment `same_host_at_claim`

Theory `interacting_vacuum_h_rho_vac`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `interacting_vacuum_h_rho_vac  fixed_slice`
- fixed `b = 0.02237`
- fixed `bc = 0.14237`
- fixed `beta = 0.2`
- fixed `little_h = 0.6732`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 2237/100000`
- verified `bc = 14237/100000`
- verified `beta = 1/5`
- verified `little_h = 1683/2500`
- unused `M_B, b, bc, beta, delay, little_h`
- premises `open=2`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `bc  []`
- readers `beta  []`
- readers `delay  []`
- readers `little_h  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=6, numeric_literals=193, dropped_assumptions=0, candidate_assumptions=14, price=199
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=199  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=6  exceeded

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |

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
| `empirical_floor` | 8 |
| `open_premises` | 2 |
| `tested_domain` | 4 |

Open premises: `regime.paired_stellar_reduction`, `regime.stellar_clock`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=16, ontology=2]
