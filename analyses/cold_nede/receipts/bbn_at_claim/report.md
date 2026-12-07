# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-6190f6ee6d81e95ce560f7e46cb694d507cc54ace9435bed26fc2d588a1b275f`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `67c56527aae2210fff998e9d34c155dae95e5bb51109f53dfb71967e0e0d5b1e`
- Inputs SHA-256: `b1f12ba1f23ca08700d24e52bbda110f568253e8ce5be48bd6ea2c6d5924c730`
- Body SHA-256: `842c37ca29879e7578a980c375e46e7e95d3cd57679acb48ab95362129c0d879`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 2 burn-down targets, 15 tested domain

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=464144877595969240508332691035020439811/85070591730234615865843651857942052864 dimensionless (~5.455997))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=490868327573899280150577972966389107295/85070591730234615865843651857942052864 dimensionless (~5.770129))  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=10, ontology=1]
