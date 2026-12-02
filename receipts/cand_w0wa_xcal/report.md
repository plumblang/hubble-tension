# Plumb Receipt: `ladder/candidates/cand_w0wa_xcal.plumb`

- Attempt: `attempt-21b6167bc5cc80e3c66f8175da6f206714bd9d3da192b5dc0b2ecfc01c2981bb`
- Target: `ladder/candidates/cand_w0wa_xcal.plumb`
- IR SHA-256: `23eaa2d9c7e4ffc9460041d0a933e175358a341d8049a1c139d8e52301c7ca62`
- Inputs SHA-256: `86bb21ce43ea0b51decc04e58486e3b24891acd45efe53211b9adf94e9e87b62`
- Body SHA-256: `1a5ef34c8efc3eca79ce00af8a9e2deec6a9765f10ffd3978b1cfde4e7ee34da`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=0, price=9
- Unused Parameters: delta_M_xcal

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 11 |
| `blocked` | 3 |
| `compared` | 5 |
| `unassessed` | 3 |

## Findings

  - cpl_damping_tail                 UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - cpl_jwst_holdout                 UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
  - hubble.cpl_observables::bao      COMPARED(chi2.hi=9511933216562958576784843475064322857764932751310570515/625217673041266174692277275085766639049411838301175808 dimensionless (~15.213795))  [assumptions=8, ontology=1]
  - hubble.cpl_observables::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=1]
  - hubble.cpl_observables::clock_rates COMPARED(chi2.hi=588500310768816874960608307756497576484267/87112285931760246646623899502532662132736 dimensionless (~6.755652))  [assumptions=8, ontology=1]
  - hubble.cpl_observables::cluster_age COMPARED(chi2.hi=6221461534166822185708713208001853005/42535295865117307932921825928971026432 dimensionless (~0.146266))  [assumptions=9, ontology=1]
  - hubble.cpl_observables::global_joint COMPARED(chi2.hi=4287291581929262776269234325741423822920171/87112285931760246646623899502532662132736 dimensionless (~49.215694))  [assumptions=34, ontology=1]
  - hubble.cpl_observables::ruler    BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=7, ontology=4]
  - hubble.cpl_observables::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - hubble.cpl_observables::union_shape COMPARED(chi2.hi=20765300062105768091953518690327663691020618471732890037/766247770432944429179173513575154591809369561091801088 dimensionless (~27.099981))  [assumptions=8, ontology=1]
  - legacy_response                  UNASSESSED(NoCatalogueEntry): Matched DES and legacy rows, survey transfer column, selection and covariance  [assumptions=0, ontology=0]
