# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-f370a042517130d7ac32880fd26fcb77d305b032448438420c692deb28529c1d`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `8cd9dfef96bf9a9958e83d1537595c104a7df223b65b9bafe841ef9219a24b4a`
- Inputs SHA-256: `4050089d5e41a875d0418f4bdf30fe390b5a2cb4e16e1313eb2f9526aa2c678b`
- Body SHA-256: `843e0378210eca01b3c396dbf6456c0d5684ff36076d6e86bef9d99f427c7b3f`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=98, dropped_assumptions=0, candidate_assumptions=11, price=105
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` |  | `regime.cand.thermal_neutrinos` (regime_approximation) is not discharged: Three equal-temperature, equal-mass neutrinos with single-momentum interpolation between their relativistic and rest-mass limits. |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

- Assumptions: 0 discharged, 2 postulates, 5 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=2653804389830670098012701855081890573375244098997250151206140144475095095846965536369898696215095735708900025076505492466121967429355749480202251461749465625740646945217674579545832519986292122039908486136328705626544493823067137955387387963420191064890062890656561347633746766962535714121089609439563407449548444546635935342477659853912652908344971106341399661396676252608791280020954535084527451919498302057876580197564941818249205429690000019560860351031421153735926163177472/524497346180632289515004451781393486389546795447733108499663414104761978007030278657256293430896665065852435376399905048780935756234976408384704004877592274481452497376700297955149848247046265535233117195047448143006197560655305726547692999058747948250304474457063039720697531023338021398992939486328068786285769275859499761807385604727595591218217931072018072612146646758408813929447519474709221984797762820817354750489148814688745141893331596579310246435628624475157654015625 dimensionless (~5.05971))  [assumptions=9, ontology=2]
