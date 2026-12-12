# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-e4106fbbb93cdd56f02c96c94911886aa291a6ff91093b8ba672c4fa75fd213e`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d20ef5bfb4a5e467a32f34fb29cd049eef21323a71e2bc1434de771b9e6552dc`
- Inputs SHA-256: `a4d1107e348140ade119acbf5b748b2e22bf7ae0a748e703114b310972da0126`
- Body SHA-256: `a759fc8d59dad8517f8609f2df29a0087468f3ef2262ff442dfd9fb7120e26a7`

## Experiment `same_host_at_claim`

Theory `ide_h_rho_dm`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `ide_h_rho_dm  fixed_slice`
- fixed `b = 0.02236`
- fixed `cdm = 0.11722`
- fixed `delta0 = -0.0005`
- fixed `little_h = 0.6856`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `b = 559/25000`
- verified `cdm = 5861/50000`
- verified `delta0 = -1/2000`
- verified `little_h = 857/1250`
- unused `M_B, b, cdm, delay, delta0, little_h`
- premises `open=2`
- baseline `flat_lcdm_same_host  no_active_readers`
- readers `M_B  []`
- readers `b  []`
- readers `cdm  []`
- readers `delay  []`
- readers `delta0  []`
- readers `little_h  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=6, numeric_literals=82, dropped_assumptions=0, candidate_assumptions=9, price=88
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=88  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=6  exceeded

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `open_premises` | 2 |
| `tested_domain` | 4 |

Open premises: `regime.cand.ide_late_dust`, `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  by consistency_graph  [assumptions=12, ontology=1]
