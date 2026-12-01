# Plumb Receipt: `ladder/candidates/cand_w0wa_xcal.plumb`

- Attempt: `attempt-e4b7d471b132`
- Target: `ladder/candidates/cand_w0wa_xcal.plumb`
- IR SHA-256: `e4b7d471b1323a9a1f2d113bb0e189cee1cfb87b05ee4a2ba482d6b125e9ba8b`
- Inputs SHA-256: `70aa49461ce7931601e40d30888e6a61ec89cd08da78bc60a6ac64e2918c7df7`
- Body SHA-256: `c193862e56f873f802130e2e45759a49ad8bb634c2bcbceca3ffb30858951bdc`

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
  - hubble.cpl_observables::bao      COMPARED(chi2.hi=19023866433152041036719522857078468605840984707609687735/1250435346082532349384554550171533278098823676602351616 dimensionless (~15.213795))  [assumptions=8, ontology=1]
  - hubble.cpl_observables::bao_product BLOCKED(IncompatibleConditioning): `desi_hrd` is conditioned on `desi_hrd_model` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=1]
  - hubble.cpl_observables::clock_rates COMPARED(chi2.hi=588500310768816874960608307756497576484267/87112285931760246646623899502532662132736 dimensionless (~6.755652))  [assumptions=8, ontology=1]
  - hubble.cpl_observables::cluster_age COMPARED(chi2.hi=199086769089433814835152996948642984701/1361129467683753853853498429727072845824 dimensionless (~0.146266))  [assumptions=9, ontology=1]
  - hubble.cpl_observables::global_joint COMPARED(chi2.hi=4939989517643454173327847099673150211277291/87112285931760246646623899502532662132736 dimensionless (~56.708299))  [assumptions=34, ontology=1]
  - hubble.cpl_observables::ruler    BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=6, ontology=3]
  - hubble.cpl_observables::sn_intercept BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
  - hubble.cpl_observables::union_shape COMPARED(chi2.hi=1300133817208740280306278532365690321135177750697989267/47890485652059026823698344598447161988085597568237568 dimensionless (~27.148061))  [assumptions=8, ontology=1]
  - legacy_response                  UNASSESSED(NoCatalogueEntry): Matched DES and legacy rows, survey transfer column, selection and covariance  [assumptions=0, ontology=0]
