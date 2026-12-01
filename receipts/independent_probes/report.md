# Plumb Receipt: `ladder/independent_probes.plumb`

- Attempt: `attempt-b31e6e02fe96`
- Target: `ladder/independent_probes.plumb`
- IR SHA-256: `b31e6e02fe96e7fb2bae5476ff9565d1a3e933911b9a965ddfbcf474a0f1f197`
- Inputs SHA-256: `900939136346e33d6c1696176c2e0a8158593d47ffc4bdd8413abdd8822bbf74`
- Body SHA-256: `bd407e8f8a8db8a1d2d7aa58572399337f12e36637b1352b15ebc12c2814a60a`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 12 |
| `blocked` | 6 |
| `compared` | 1 |
| `conditional_result` | 4 |
| `conflict` | 1 |

## Findings

  - epm_total_error_unavailable      BLOCKED(IncompatibleConditioning): `epm_statistical` is conditioned on `epm_statistical_model` requiring `stat.epm_stat_only`, which the model does not grant  [assumptions=5, ontology=0]
  - epm_under_declared_sensitivity   COMPARED(chi2=[0, 1])  [assumptions=5, ontology=0]
  - frb_bbn_refit_reuses_prior       BLOCKED(UnknownDatasetDependence): `frb_with_desi_bbn_prior` and `desi_bbn_h0` both read the shared lineage origin `desi_bbn_prior`, so the joint comparison would count it twice  [assumptions=8, ontology=4]
  - frb_reuses_planck                BLOCKED(UnknownDatasetDependence): `xu_frb` and `planck_2018_h0` both read the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=9, ontology=4]
  - lens_des_shape_reused            BLOCKED(UnknownDatasetDependence): `tdcosmo_2026` and `dovekie_inverse_mb` both read the shared lineage origin `dovekie_shape_sample`, so the joint comparison would count it twice  [assumptions=6, ontology=2]
  - lens_pantheon_shape_reused       BLOCKED(UnknownDatasetDependence): `tdcosmo_2025` and `r22_intercept` both read the shared lineage origin `pantheon_shape_sample`, so the joint comparison would count it twice  [assumptions=11, ontology=0]
  - maser_sbf_share_anchor           BLOCKED(UnknownDatasetDependence): `mcp_masers` and `trgb_sbf` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=7, ontology=0]
  - mass_sheet_hubble_scaling        CONDITIONAL(ReviewedAnalytic): every output is invariant under the declared scaling  [assumptions=1, ontology=0]
  - sheet_fermat_offset              CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=1, ontology=0]
  - sheet_rescales_source            CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=1, ontology=0]
  - td26_reference_membership        CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - td26_reference_outside           CONFLICT(ExactWitness): 19/250 <= 147/2000 (in pc^-1)  [assumptions=0, ontology=0]
