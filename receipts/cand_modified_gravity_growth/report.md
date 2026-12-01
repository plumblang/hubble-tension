# Plumb Receipt: `ladder/candidates/cand_modified_gravity_growth.plumb`

- Attempt: `attempt-283036198eb7`
- Target: `ladder/candidates/cand_modified_gravity_growth.plumb`
- IR SHA-256: `283036198eb754c8261f92ce7ea71e5e816e813354f2ce0c301ea4dce40f7486`
- Inputs SHA-256: `9c5c38e2064b4dcfda2c732d7e1f6e6240a8723b3e8da2902bde3a52a1b5882a`
- Body SHA-256: `b01e65939463455a8c78a0d6105c0104f3fa9ce25df04ceffeda850e84c18f51`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.modified_growth_audit::shear BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=2, ontology=0]
  - hubble.modified_growth_audit::velocities COMPARED(chi2.hi=5085390396921523815598387759678096074859375/955853168680916143868619272275836905979904 dimensionless (~5.320263))  [assumptions=6, ontology=0]
  - weyl                             UNASSESSED(NoCatalogueEntry): Weyl-potential response Sigma(k,a), nonlinear power and survey windows  [assumptions=0, ontology=0]
