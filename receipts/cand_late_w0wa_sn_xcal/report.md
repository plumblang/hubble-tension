# Plumb Receipt: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`

- Attempt: `attempt-d7291eef808b484dfd0aa2c2b6b95a025d650da8df192394493632c637e961b1`
- Target: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`
- IR SHA-256: `36dbf1aab75471315d83d84ad819f8b301098c9b3058a14e879ed410eaeee852`
- Inputs SHA-256: `49e24b44a46e34d0e16bb54cf3f1d83b76da42cb147e2012144c6b1bfbb7571c`
- Body SHA-256: `1da37a40a2650f9df1c5d935eec14dfbc8cd67858155de227d6c4efe0fcb2206`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=5, price=14
- Unused Parameters: Omega_m, delta_m, w0, wa

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=7, ontology=4]
  - hubble.resolution_audit::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
