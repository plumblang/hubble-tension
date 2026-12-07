# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-95904bd8784f39600021f25deccfa1744ccc9bb85ac71feedb380f874d956416`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `1ddfe5215b3dc6248eddf42fb5976645c6e2b5e8a3e49d3292bc72363ced6b81`
- Inputs SHA-256: `8843efe21e3615505e1b73001deb6e847b3f3d3ec082c1268dfff771c8deedb9`
- Body SHA-256: `f7ffb472fffdb652e292302b2c23d0a45e24902a049e616e8f460a8090b67d57`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=0, candidate_assumptions=9, price=88
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.cand.ide_late_dust` |  | `regime.cand.ide_late_dust` (regime_approximation) is not discharged: Late background drops radiation and treats the massive neutrino as nonrelativistic, including in the age integral. |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 2 burn-down targets, 4 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  [assumptions=12, ontology=1]
