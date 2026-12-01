# Plumb Receipt: `ladder/candidates/cand_early_rd_shift.plumb`

- Attempt: `attempt-eabe88d321a8`
- Target: `ladder/candidates/cand_early_rd_shift.plumb`
- IR SHA-256: `eabe88d321a879e8884fdd6ce8aaff76684d53270a99a506cc74d2697e45ce6b`
- Inputs SHA-256: `3f351300aaa9992f1e8c63f6068381b2fff17aad40479468baba0729c5f6e6e5`
- Body SHA-256: `5d0b94fef489dfbafdf74e280488658caf4bc72b9c78edf60e0c1802ffe4b44e`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 2 |
| `compared` | 1 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `early_rd_shift.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=5, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=5, ontology=3]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
