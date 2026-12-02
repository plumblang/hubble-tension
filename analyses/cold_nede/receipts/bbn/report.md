# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-a225f269369ee409feff80066e5c240e2f757a2ba88d433a3df1701e0facdcf5`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `54fb604aae4f75ef5f20724395d80afcaa30886cc5c93b3d81875bbfcebf73a1`
- Inputs SHA-256: `1139d580f17ba39694321620a8b04b64b8b6a12b4e5f9828f65829ebbf2b5c5c`
- Body SHA-256: `51546404bfc9db7a536997dfd8c3bb668753c39297c202f27248787dcadccd49`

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
