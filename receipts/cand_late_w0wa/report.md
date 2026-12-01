# Plumb Receipt: `ladder/candidates/cand_late_w0wa.plumb`

- Attempt: `attempt-cd907a833d4f`
- Target: `ladder/candidates/cand_late_w0wa.plumb`
- IR SHA-256: `cd907a833d4fc80b081a707f84f23cf26c5850e9a1bb4dc04c266109609ec295`
- Inputs SHA-256: `6668810cc3501fb20bdf81f5f558ba2e983d183708b4d26a599f84659b0b7197`
- Body SHA-256: `37dda36fe13879d03a5babf495bee10cbaa3e468531e45d33e78192f10ed4ca2`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=3]
  - hubble.resolution_audit::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
