# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-efb5e4717dea94434283c7cfa48d57fcf7e7e3be51e169df8129898486393aad`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `fb549c45d554592834a5ea82cc2f14d80e5875940891930df32fd18e0d15515c`
- Inputs SHA-256: `8cb9573dc8772978ecb5597d125f332a10cdb5f3eb9998768aedf99e76126a26`
- Body SHA-256: `96cb339e40637f5ed4e1a4b1b94229d9783d77e4ca632401c7ccc7d43bdb0170`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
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

- Assumptions: 0 discharged, 2 postulates, 3 calibration floor, 1 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
