# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-f7fddc21484c6fd5dc26e6eb66a6560653ed75f3879bc8b5051cfd48f2f90959`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `5a78b1314d1230477882c3a247b5e9f9a93b327cc2dc0d178fa025fed58b4bc7`
- Inputs SHA-256: `ac974fc1394bce208ec48d7e1aff479a49aa8b59772007189405fc79f728fcc8`
- Body SHA-256: `5e2c4dfe82698b95e46d048d4bccf2afe9dc588fa407f6eff353bc8c5a2e0869`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 3 |
| `open_premises` | 1 |
| `tested_domain` | 15 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=276405607921164368768533512251398380509/340282366920938463463374607431768211456 dimensionless (~0.812283))  [assumptions=10, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=743729216841257481735359703527339322839/680564733841876926926749214863536422912 dimensionless (~1.092812))  [assumptions=21, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=190918000998928744198292679024542561821/680564733841876926926749214863536422912 dimensionless (~0.280529))  [assumptions=10, ontology=2]
