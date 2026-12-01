# Plumb Receipt: `ladder/candidates/cand_late_w0wa.plumb`

- Attempt: `attempt-366f30a693ba`
- Target: `ladder/candidates/cand_late_w0wa.plumb`
- IR SHA-256: `366f30a693ba10c7231f406f23b20a21f04daf951f1b35df41e5087a90b12800`
- Inputs SHA-256: `20a1fdb14f106bef09071752c6275db6d5cb0f2b17c6ff9e7c3de54206bebe2f`
- Body SHA-256: `846dfd786ee333b2d54b82ddc5ac843089c57cdc2e9251d97a9c45815e19768f`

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
