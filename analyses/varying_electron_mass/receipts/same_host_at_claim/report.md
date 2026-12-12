# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-261609898e3936079003b8ac2480497fdab8f9277ddf39e1b155ae05b5a62a6d`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `3b03015ee769d302a4d786619f8bc066a5148580aa47cbeb2db9951f20e0391f`
- Inputs SHA-256: `eac821538525d9aa689822990caf3500162d57ff4774b1d779f0a58d898db31f`
- Body SHA-256: `9d7ebb2adef44d615a8c18e8de7a0ba330f87078c9198762683e0825b35ed15b`

## Experiment `same_host_at_claim`

Theory `varying_electron_mass`.
Published fit `act_me`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `varying_electron_mass  fixed_slice`
- fixed `b = 0.02269756303`
- fixed `cdm = 0.1199036898`
- fixed `little_h = 0.6949951035`
- fixed `mass_ratio = 1.007901667`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 2269756303/100000000000`
- verified `cdm = 599518449/5000000000`
- verified `little_h = 1389990207/2000000000`
- verified `mass_ratio = 1007901667/1000000000`
- unused `cdm, mass_ratio`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `cdm  []`
- readers `mass_ratio  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=13, price=13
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
| `tested_domain` | 4 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=11, ontology=1]
