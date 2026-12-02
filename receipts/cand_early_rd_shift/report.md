# Plumb Receipt: `ladder/candidates/cand_early_rd_shift.plumb`

- Attempt: `attempt-47dd49d2626aa868a7be1cb766192aa2db7468529ef27100773500e8cb6b12cf`
- Target: `ladder/candidates/cand_early_rd_shift.plumb`
- IR SHA-256: `62249c692005f0eb9ff3af6866e250ade4749630259a613d1f028765e46f7804`
- Inputs SHA-256: `dd8cc0238d1d79b486353a0759826f39f2d289a7feaffddbd38491ce7137ee25`
- Body SHA-256: `4b24188055128d48e3a8b20358d4f9b15ae924392a8d21f04f933ec75d29079b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=5, price=9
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
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `early_rd_shift.early.hr_d` asserts it, but candidate grants carry no authority under audit  [assumptions=5, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `early_rd_shift.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=4]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
