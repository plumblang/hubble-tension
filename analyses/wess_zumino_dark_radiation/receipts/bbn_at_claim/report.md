# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-ea9bd0cd81b00e6ddfb46129c03d3ce3fef458dd9ea91530e059b9e9a78b12c3`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `2ceb26603afd19785b0ee35ba833e09e687b1b85018f7a93ac79a3a2bb1d8c9a`
- Inputs SHA-256: `dce5d38076a58c869b25b1124df9e26e2c11c8d560ae8ab3a3cf5d73dbe51f7e`
- Body SHA-256: `693fa6cc0b5a23642ed6b3301407755e061f1d19c1d2bea583c65d0dcb2d41eb`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=276405607921164368768533512251398380509/340282366920938463463374607431768211456 dimensionless (~0.812283))  [assumptions=10, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=743729216841257481735359703527339322839/680564733841876926926749214863536422912 dimensionless (~1.092812))  [assumptions=21, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=190918000998928744198292679024542561821/680564733841876926926749214863536422912 dimensionless (~0.280529))  [assumptions=10, ontology=2]
