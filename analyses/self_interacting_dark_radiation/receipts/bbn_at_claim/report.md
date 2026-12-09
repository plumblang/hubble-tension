# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-18322db77ec54fd25992ce01f590e9316ea7e4967b15eb31cc01702b025fbe2e`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `d1679cf35edafa25c1760680f111ef8531f27c597eb0da831283bbeff2db9337`
- Inputs SHA-256: `191ff9caa2509e9a7cd2efb9e0f3bc56d544dbb8bd084939ca117cc645b1f09c`
- Body SHA-256: `e08ba14f065e462e591786d147b9b33b8027a0e5dc4836fd6c947be0b9f5694d`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 3 |
| `open_premises` | 1 |
| `tested_domain` | 12 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=507256479449805034921671358262505645643/87112285931760246646623899502532662132736 dimensionless (~0.005823))  [assumptions=8, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=501637318206567364695194554042848209169/1361129467683753853853498429727072845824 dimensionless (~0.368545))  [assumptions=17, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  [assumptions=8, ontology=1]
