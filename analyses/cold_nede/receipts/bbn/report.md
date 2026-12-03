# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-20d83d76cec3e94c63dc92a93bb19fd8e13a2e7bb7e707be412ad8745b60cded`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `1ba448496d63408327279d0f7d8ae6ac469498fc1c85d7b93f08cd4ed8fdd9ff`
- Inputs SHA-256: `299decd5ae7ccf186b7464271e1ab7126b5893090d76cc10ac7fd1d5bf0bd38a`
- Body SHA-256: `d5b8d151d0b4486c4821ee8f2d8bf1d01ca5b78042312faa4833d3086670694e`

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
