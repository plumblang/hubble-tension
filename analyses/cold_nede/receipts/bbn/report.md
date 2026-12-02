# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-4d0c6874c44846266911c8b52d2c62f6ae5fc23b8d729c882ede67bec52bb605`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `085137d86c9ffe643609e68726a47f997574105275ab63ca844fa88a0c7e77d2`
- Inputs SHA-256: `4445d39300553c1ee9b80b97f9923ca72ab54df989cb0fdd37f80a2f116a7bee`
- Body SHA-256: `9f9d267292f253025164a3071960d04fd970aa37ae5725df40bc5464c66cad39`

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
