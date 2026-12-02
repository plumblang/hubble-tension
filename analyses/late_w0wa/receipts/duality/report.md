# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-3d5410345b5ab410973221a6d090a42d1fdeed73ebf97d4283219d4872f42d81`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `0a476f11e9a96fb7eb2213851194d3f98d21a9d874dbcade4a96941c45582818`
- Inputs SHA-256: `afb90cc23faaeb6979cab1fabe7c1ee4a589873f926063104a3cd2d41b861b8c`
- Body SHA-256: `9e91b29548bd53c50cc33eea690aeba26ee535cdbe84e4400eeb551fd7a809aa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
