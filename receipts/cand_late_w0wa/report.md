# Plumb Receipt: `ladder/candidates/cand_late_w0wa.plumb`

- Attempt: `attempt-54052a12402634cf2c8a9748381d568775040b9dfa167670614fb0a31e27abc6`
- Target: `ladder/candidates/cand_late_w0wa.plumb`
- IR SHA-256: `40f181021ec694a2657b8859153a8c213add257abc05091c485bc954194f85b4`
- Inputs SHA-256: `3a84495866e2a220d0924d8f19b826eadb67d452a79601566e6fb3cc8cfcae34`
- Body SHA-256: `df9a4ecc9b5c2ff3e91b7a44457020e301c24286ae90cbd3b84237457413b27a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=5, price=13
- Unused Parameters: Omega_m, w0, wa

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
