# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-a9918d0c94bb63fc2e89371642b2477ee72f002b3d86a5e9bfcbf1530267c864`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `3330e1b0e4475a8f98f53f94f5c5a982d132f3cf2165dd5cde153e7da795d351`
- Inputs SHA-256: `860a1ed393253616a553f357a86639615a293803ac28aa0b024649ddd4e9b74c`
- Body SHA-256: `601412b46785e8ebb1bd36517a70d905339b8ae906ba70ca7fd59713ab0f4ac0`

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Limits Exceeded: limit price <= 12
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
