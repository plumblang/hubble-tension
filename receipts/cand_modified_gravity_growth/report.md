# Plumb Receipt: `ladder/candidates/cand_modified_gravity_growth.plumb`

- Attempt: `attempt-dc209633e161abb61c7ead06b30ab2486a3b52a583d8632a2846ea944d4a9c07`
- Target: `ladder/candidates/cand_modified_gravity_growth.plumb`
- IR SHA-256: `375c3f66a30bb9f4f056160349726e56708264edb240f0dfeb66c959a2ba3786`
- Inputs SHA-256: `2fdd01620b80923f6261b5c8cb518bcd294417c4d43e10e4929f2ccae18c26a7`
- Body SHA-256: `61f3cd88a62f7ea88c66198a9d16c001900fa87bcc7bf77c563ada44fe357b57`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=2

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.modified_growth_audit::shear BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=2, ontology=0]
  - hubble.modified_growth_audit::velocities COMPARED(chi2.hi=1271347599230898743454997386604175633140625/238963292170229035967154818068959226494976 dimensionless (~5.320263))  [assumptions=6, ontology=0]
  - weyl                             UNASSESSED(NoCatalogueEntry): Weyl-potential response Sigma(k,a), nonlinear power and survey windows  [assumptions=0, ontology=0]
