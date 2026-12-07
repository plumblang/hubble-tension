# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-f4aa7fe93abdfe9e8a9ad03cb069992c2a46b8d0eaeb45fce7e3627cd7054b06`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `c2cd721f0065eddbaf2f46bbd0e515655cd751ba15a961b2e7575ea26738e83a`
- Inputs SHA-256: `f094f42e24b70259b399f2597ea5ee9441ed1c71ab386aad986217436185dab7`
- Body SHA-256: `b9a8a09dfd35260da106269314575813e16c9c02ee317df07e7141076f2f5c92`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12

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

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 2 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
