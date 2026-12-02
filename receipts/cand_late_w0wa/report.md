# Plumb Receipt: `ladder/candidates/cand_late_w0wa.plumb`

- Attempt: `attempt-bc69a1e791a1a9f654043ea588f5f4a97dabf7cd105d3e5a4868bb8fe5d64720`
- Target: `ladder/candidates/cand_late_w0wa.plumb`
- IR SHA-256: `d9121b47c6a483a7e2ddd927dec94831b98994fa7c8ac7e23c10a39fba5cbad7`
- Inputs SHA-256: `75ac00268eb9c9de514685c721ca44f3fc6c0ccba0504cbb1f87d9b67747a433`
- Body SHA-256: `5a023ee08deae9c37681adb3f059868972904cf42695a9d56a3ff16ad1366a10`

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
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=7, ontology=4]
  - hubble.resolution_audit::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
