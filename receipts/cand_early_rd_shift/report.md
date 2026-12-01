# Plumb Receipt: `ladder/candidates/cand_early_rd_shift.plumb`

- Attempt: `attempt-7b7960ade7971236c72a5b64630d9fa058621bd51cc1fc17bb1df01dbd854e9f`
- Target: `ladder/candidates/cand_early_rd_shift.plumb`
- IR SHA-256: `3fec19a3aba7aae3081babebdba0a25c415a573c1e91d5038c1297124c23208c`
- Inputs SHA-256: `98593afc1b72c48d680831776ff1d64489c46190fa6d7cf4502c0ca5ddd1562a`
- Body SHA-256: `04772b7b322a46703aae9b1bdb100a0d77133e14c39cf5dd8a0d9e9a9d2b5d5b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=4, price=9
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
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `early_rd_shift.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=5, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=5, ontology=3]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
