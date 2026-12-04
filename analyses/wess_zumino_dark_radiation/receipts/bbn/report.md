# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-844a977f1c602c02e5d0821bb83e286cb19a9fe2d0ed1ed63391b867d674b0ff`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `6f6025743fc2a0b9816f9e571fab2c21313eecd6dd1d19a911e4b47320194ac8`
- Inputs SHA-256: `22da3f322c4b3a57ea3e1a49a18207483b4f2a5643df9ca2b95428d38fd87728`
- Body SHA-256: `bc67f6b2e716692ceee25ed27075f19094d95c6a8f912741951fb539cc61dc84`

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
