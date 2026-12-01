# Plumb Receipt: `ladder/candidates/cand_delta_neff.plumb`

- Attempt: `attempt-f37490bdbf191e486de9fb3994de0998f246ed305b0955cc6af51678885d9231`
- Target: `ladder/candidates/cand_delta_neff.plumb`
- IR SHA-256: `33ca5818c0cf2c2fee8525e8ca0b07c84227408dabedd878968614922a5af30b`
- Inputs SHA-256: `e90ab432b2fba8e3e8c97725d4f60163d1a7a406a007b5cf8225a9ff73f5edbe`
- Body SHA-256: `62916bc92b050dfb4d66d7634b1d13c144aec55a15f625835586b15f69e21754`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=8, dropped_assumptions=0, candidate_assumptions=3, price=13
- Unused Parameters: Omega_m, r_d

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
