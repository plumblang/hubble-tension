# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-54ff971b9744fbf6a526a5f32717af8063a58598908d6bd1a64985bb0e39d7a1`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `8b1668fa59f59cb9a5155bdedd3130ce97e1c6d6e2aaec4ef77a1232bb27f7d8`
- Inputs SHA-256: `04536580a98b9fe819535c08bf360acf5dd5f4c9bf51bd3fceed96a9b2a8e1a4`
- Body SHA-256: `4a787ff8360daf47e2e79fa6e6c4cac00e00c87fc34daedfc1beb81810c8b671`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=4, price=11
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=1971651918364068855891639087892092712502548121929/338596178912743096988731548734082534551104688304900 dimensionless (~0.005823))  [assumptions=8, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=501637318206567364695194554042848209169/1361129467683753853853498429727072845824 dimensionless (~0.368545))  [assumptions=17, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  [assumptions=8, ontology=1]
