# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-bdd2a629e7f752623f925bfb99b4d7852b3afc5d6f0bf96e798b7df6c50c940d`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `f218236664906ca4bf6b95481f331729f1750e630881d5b9f1d69d91cb5d8e61`
- Inputs SHA-256: `d4829ba65786fe0a299a31bb68ade332440e11e1f69816a50d65c29bdcf845a8`
- Body SHA-256: `5fc7589cbd2527a65808a67d3314e078f95aab67c2014891f4e46a28bb5deed2`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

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

- Assumptions: 0 discharged, 2 postulates, 3 calibration floor, 1 burn-down targets, 15 tested domain

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=276405607921164368768533512251398380509/340282366920938463463374607431768211456 dimensionless (~0.812283))  [assumptions=10, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=743729216841257481735359703527339322839/680564733841876926926749214863536422912 dimensionless (~1.092812))  [assumptions=21, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=190918000998928744198292679024542561821/680564733841876926926749214863536422912 dimensionless (~0.280529))  [assumptions=10, ontology=2]
