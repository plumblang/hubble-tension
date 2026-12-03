# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-bdba0a6810fc28d487cedec47dd5911821ef0ed4e69524c0a9e20b024301a705`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `81d497254d35ccd9881e9cadb816586eeaa610264e2919ef6f33fd5a741c1a84`
- Inputs SHA-256: `348d9eac958b9478cbd44780c0cefc887bc31c771557750abbcdb97f7b293cab`
- Body SHA-256: `aa3485452b0d5e9ef306b07d93d56cef0fb37eada70406ec6a9790447c34da93`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=2, candidate_assumptions=4, price=13
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=1971651918364068855891639087892092712502548121929/338596178912743096988731548734082534551104688304900 dimensionless (~0.005823))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=501637318206567364695194554042848209169/1361129467683753853853498429727072845824 dimensionless (~0.368545))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  [assumptions=6, ontology=1]
