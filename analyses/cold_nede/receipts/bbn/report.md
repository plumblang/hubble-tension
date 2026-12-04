# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-3a794d52549c2cc1e9185b985f1bb19e37ca620ff9b76b2d2bd2f4821e89be44`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `01b235688aa6905ffeb918f770539bb64a78cd638890618c2d71ec94e256533c`
- Inputs SHA-256: `dfbc4dd09bde43b8fa7959f9fcd786f4bd03ee77b1b9d69320b095c0e1fd2d71`
- Body SHA-256: `603ae206ce71b692afe118621ea1cf8bc6f2e5fb6a1862efdaf9f6de2c38759a`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=3, price=18
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=26203712602143458430427213679067690287/21267647932558653966460912964485513216 dimensionless (~1.232093))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
