# Plumb Receipt: `ladder/candidates/cand_delta_neff.plumb`

- Attempt: `attempt-d933d396e5fe`
- Target: `ladder/candidates/cand_delta_neff.plumb`
- IR SHA-256: `d933d396e5fe2d622d6da7d5c74f0fa8929676ba9ffbf6a0ac2ffd662acc5370`
- Inputs SHA-256: `e7350ef8f9d2ab05af718460f7f084a1a001145170ff6368c5f45d1582eb2fcb`
- Body SHA-256: `fa43d5e3ccc1dc502991870f95d92ced417e657f515f41f925ee1882655b6b11`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 2 |
| `compared` | 1 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `cand_delta_neff.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=3]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
