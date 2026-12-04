# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-eac40d76c37c9a5fd2e8fc1ee00ed519ec843b2b7857995f55384003683964d5`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `b37cfd5f54ae0ea24e47e89db44d5fca5e1076836d0c725f783535e4a9b77288`
- Inputs SHA-256: `8e5175535be5ca6b990ad84687babeb51e2b541bc2ba87ee8dac9caadc78f302`
- Body SHA-256: `18dfcc6f2496265ed6e2070f372f0a3a53627d3c6138a7d4e8966fed87cb6c98`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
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
