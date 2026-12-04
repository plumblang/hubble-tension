# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-1e6036f8c6fc08d97454555de48fd41341b5b13b7d614d875e670b4f66d43aa2`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `37c83b39a28b64b9d93e5aa37a4c75ed8992917fa51523c9a502370aa26da555`
- Inputs SHA-256: `d9998712bdc014c7c419be718a646207f0e9ffc24c3d5d0eb4ad5887741f5309`
- Body SHA-256: `146fadfca0fe474affb00ebd7886fbbc2f2009cf0da36b4de727246d4b25ca7e`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Limits Exceeded: limit price <= 12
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
