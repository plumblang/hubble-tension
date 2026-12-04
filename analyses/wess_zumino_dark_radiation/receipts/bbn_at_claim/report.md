# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-535e183eb021c574f8126a21537cb73d60e1a284d739ebece8ef4acfe58febed`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `2ceb26603afd19785b0ee35ba833e09e687b1b85018f7a93ac79a3a2bb1d8c9a`
- Inputs SHA-256: `dce5d38076a58c869b25b1124df9e26e2c11c8d560ae8ab3a3cf5d73dbe51f7e`
- Body SHA-256: `a7fd3b9aef7e8fef5e30a3e2472cebc81a6e5a3c2725b65da0e1369d69737922`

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

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=1119497134702731017053195095319465161414571018465441/1378210585606157779965816448461971202713949624202500 dimensionless (~0.812283))  [assumptions=10, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=371864608420628740867679851763669661419/340282366920938463463374607431768211456 dimensionless (~1.092812))  [assumptions=21, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=740550371490122653277433918387742671830335424029609/2639837332428943396005405729093786204253528155750400 dimensionless (~0.280529))  [assumptions=10, ontology=2]
