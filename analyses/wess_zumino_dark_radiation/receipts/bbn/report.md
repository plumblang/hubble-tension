# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-7921e51cf79e761f1a352f872d53860177e1fb97b6d693de0e3b0eb8a70b4a82`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `e8edb87150b7dcd8a821756d0f6ba9145cefd651833e400b36b0bca815d8be98`
- Inputs SHA-256: `fc02997fc58ec0f9d8ea2ec0b785c481632415ff0fbcd93082d2afc0deceb821`
- Body SHA-256: `c54cf8990170573f498a04a0ddf075390f950440192021815400deec96795fc0`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=26203712602143458430427213679067690287/21267647932558653966460912964485513216 dimensionless (~1.232093))  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=2]
