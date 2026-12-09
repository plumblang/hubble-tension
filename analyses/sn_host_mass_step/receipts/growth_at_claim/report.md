# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-6b9c098e4b45d34ea25a194ca83cba5e1e78a541a1da876091ff391f8bc4d18f`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `82cd9b3b9fe9a53253c673e988ee7bebd65d5ac5e1fadf3001a6032fadf76cad`
- Inputs SHA-256: `c4f401a81dae36fbf467c06afbea13fa0348a2fef5dbaee8be35695568dc490e`
- Body SHA-256: `5f2d36e8c6490f2972bd373756d070a77e2a388544d3418ec64781b5df1f8389`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0
- Fixed Parameters: `little_h = 0.73264`

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.velocity_index` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 9 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=155584057443345718507006646457208101219/680564733841876926926749214863536422912 dimensionless (~0.22861))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=5221189319305855788838500992410399110421875/7646825349447329150948954178206695247839232 dimensionless (~0.682792))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=1849490791442230111223189547130241792515625/1605653654294204866190571715630682028430589952 dimensionless (~0.001152))  [assumptions=6, ontology=0]
