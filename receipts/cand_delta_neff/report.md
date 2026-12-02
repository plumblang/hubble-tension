# Plumb Receipt: `ladder/candidates/cand_delta_neff.plumb`

- Attempt: `attempt-d3303a44468a64138fb265157ed72ed35caf6ac8f13ded3dee7b13f563932996`
- Target: `ladder/candidates/cand_delta_neff.plumb`
- IR SHA-256: `6804f93141d3b42d7affabf74b268802fd25e00b9939304edf003a98d1985700`
- Inputs SHA-256: `e62cd27b745110d5c218e70a0b0a1515f3d5c1ccf1eb8d5314b1cff6fddddfcd`
- Body SHA-256: `202517ce341f9b5335d0a21e1c4d97ec7ed65ab02691a2670905127bd40ce129`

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
  - hubble.resolution_audit::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant; candidate `cand_delta_neff.early.hr_d` asserts it, but candidate grants carry no authority under audit  [assumptions=6, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `cand_delta_neff.cosmo.drag_horizon` asserts it, but candidate grants carry no authority under audit  [assumptions=7, ontology=4]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
