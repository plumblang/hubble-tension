# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-4ad443e0290ce7b07d23896bdd118e34f789c161f2f5fd4c41523df8cb44f95e`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `625729f4ec5cbf53325c85ef591a870d75f61f20541f32a77c33821cdcb5dbdd`
- Inputs SHA-256: `b386958f8b0474f3152249bab8f39a66bbb35df5b54f82c6f299fcf3ae8f9b16`
- Body SHA-256: `d10bd006887e5b6c9eb977109efc027d6b7df93abebd158ae2f88e2f1d83b28d`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=5, price=27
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
