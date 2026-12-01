# Plumb Receipt: `ladder/candidates/cand_w0wa_xcal.plumb`

- Attempt: `attempt-a83c9d1afffb112e4ccd9fd3ff17d278a0f56960fc1d6ad97e011cfdeeb45b3c`
- Target: `ladder/candidates/cand_w0wa_xcal.plumb`
- IR SHA-256: `d995bdcdea8d03dac6f77c363efd291e308ad57fbd417cb2b90ee1b105a9a280`
- Inputs SHA-256: `fbc2f4d1776d881fbc41abf0985d99c92e24c0948486679515f322bd6515169f`
- Body SHA-256: `b4ba56839cf61196ddc0ddeb6a77cab8f337c2da2d13c7b5c8abc838e2af994e`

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
  - hubble.cpl_observables::ruler    BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=3]
  - hubble.cpl_observables::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - hubble.cpl_observables::union_shape COMPARED(chi2.hi=20765300062105768091953518690327663691020618471732890037/766247770432944429179173513575154591809369561091801088 dimensionless (~27.099981))  [assumptions=8, ontology=1]
  - legacy_response                  UNASSESSED(NoCatalogueEntry): Matched DES and legacy rows, survey transfer column, selection and covariance  [assumptions=0, ontology=0]
