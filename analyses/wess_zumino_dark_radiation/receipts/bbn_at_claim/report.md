# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-a1acac69d9d779d0c2dcf48af897d2553712e1dc433cc5b1a1dd9fcb64ec0b00`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `d9d6913451a9d4da0af46cd23cd14cc436bfab5e28325a65fea4b4bee9fca390`
- Inputs SHA-256: `054c1fa4e8dd636f54fd14921ff374734bd603adacc60d2de8d97a615e291c9c`
- Body SHA-256: `95dbf83677ca12020649bcf60bc828cccd194c8278f79924be6dd8ec4120850f`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=2, candidate_assumptions=5, price=30
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=1119497134702731017053195095319465161414571018465441/1378210585606157779965816448461971202713949624202500 dimensionless (~0.812283))  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=371864608420628740867679851763669661419/340282366920938463463374607431768211456 dimensionless (~1.092812))  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=740550371490122653277433918387742671830335424029609/2639837332428943396005405729093786204253528155750400 dimensionless (~0.280529))  [assumptions=6, ontology=2]
