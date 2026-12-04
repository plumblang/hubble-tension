# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-97bea369f243a9870fce565fc47f07fe0bc2d8fa76208d3d2d9340af63ee1d02`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `51afb86c517ba91b3475e9a69106f3a4ff5a804c0913e9a54258f157af0525b4`
- Inputs SHA-256: `968e2ba3cf4c39dd7de7472ecfce9e0b643660251518b58cb4eca3497a10bf8a`
- Body SHA-256: `f4976dba9fe34660f01d0b2bdd0cb6081347d0736e20a6673a52ce3b06105a80`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=5, price=27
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
