# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-f438449ab76cdb383a6d37873e8a836f9f3e6c7f63d5bd27adeb02594637a6da`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `2cffd3e7d4fc436a3cc539d9c5737891242d935a1ad4869e6e4f7437dde7a0ec`
- Inputs SHA-256: `3ddf0c073b7ab0986071da2110c7cdb64bd102097a3b5b01332e3aed0a149c43`
- Body SHA-256: `22dba8e30cde4ba8cdf78185c6d4b05df4d68e9ded698d9dabe129d6b51e732a`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Limits Exceeded: limit price <= 12

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 1 burn-down targets, 6 tested domain

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=564294142887350171883695481569944252191/85070591730234615865843651857942052864 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
