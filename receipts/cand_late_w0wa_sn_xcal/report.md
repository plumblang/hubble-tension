# Plumb Receipt: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`

- Attempt: `attempt-2bd626f804b1`
- Target: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`
- IR SHA-256: `2bd626f804b1cbca2e1e1dfad769d2af81ec8629d216be1081673b61ce0eda39`
- Inputs SHA-256: `3bba9cfba2fbaa2ec360c7957e6cda1f993fdf5d27474f9dd8f8647fcb568f2f`
- Body SHA-256: `9279df6b741ad043423449807f9267e8cc68c2a78da78539ef6c0f09cea06121`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `early_rd_shift.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=3]
  - hubble.resolution_audit::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
