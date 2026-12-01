# Plumb Receipt: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`

- Attempt: `attempt-8d8562543ae7`
- Target: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`
- IR SHA-256: `8d8562543ae72495d8cadf1180001c7dd7ebd806396b517c58ea9e1f72a11220`
- Inputs SHA-256: `cc69e176304e5df68a9cfbc074738aca88f3ed4dc0cd3d780c2a840c1e2416d4`
- Body SHA-256: `2c8f85aa0a2005c85fd356b221a116cb41d43c36f43903334ddb6bae4d53b1e3`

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
