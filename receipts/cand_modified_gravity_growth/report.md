# Plumb Receipt: `ladder/candidates/cand_modified_gravity_growth.plumb`

- Attempt: `attempt-3406c75fcdea94c854f325031b22437f23b832ecf11e25f5f395e946999d0f6c`
- Target: `ladder/candidates/cand_modified_gravity_growth.plumb`
- IR SHA-256: `283036198eb754c8261f92ce7ea71e5e816e813354f2ce0c301ea4dce40f7486`
- Inputs SHA-256: `4088251399b7606fd68347bfb9c872f388fc387eae3d8ba90342a23bb9c4fa59`
- Body SHA-256: `a04ba980f8596c0bd27e8863d243d72b6248cf257e1c50ed5a7e3638e5450da8`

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
