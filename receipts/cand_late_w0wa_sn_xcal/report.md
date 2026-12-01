# Plumb Receipt: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`

- Attempt: `attempt-09a8c94006d21e17d2bcc665dd5c1330781ded95e887c45c6afe1bd1aaaf2058`
- Target: `ladder/candidates/cand_late_w0wa_sn_xcal.plumb`
- IR SHA-256: `a5890642ce5da4a8eeef42c73fabb4a7a6ab7f99773d3696afac154e5d5175a9`
- Inputs SHA-256: `9bb0a6228223d79f694d951bec88e17686d77cdcebf7decfba6917204357e184`
- Body SHA-256: `1452fe55b66730705fe98618b13462c9abdd0d460fd835126f591c10abfd7dc7`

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
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `early_rd_shift.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=3]
  - hubble.resolution_audit::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
