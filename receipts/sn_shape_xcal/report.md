# Plumb Receipt: `ladder/sn_shape_xcal.plumb`

- Attempt: `attempt-63e84abf23de8d2301048844a395d66020564115d925106188c464c6c52ca04f`
- Target: `ladder/sn_shape_xcal.plumb`
- IR SHA-256: `1860cbceb25c4ae0a8ab15d847469098904fe6621dce8ab172eb845d700a3a82`
- Inputs SHA-256: `47b86692ac102f1c7311b731101ec1ee5cf51229e078e63cf9ae66ad73a844ef`
- Body SHA-256: `c2dae2f3bd3ac1f02419f626d7128e02a88c11d73e6b27ab742075842d7ed99c`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `blocked` | 2 |
| `compared` | 3 |
| `conditional_result` | 1 |
| `conflict` | 1 |
| `unassessed` | 3 |

## Findings

  - cpl_common_geometry              COMPARED(chi2.hi=4287291581929262776269234325741423822920171/87112285931760246646623899502532662132736 dimensionless (~49.215694))  [assumptions=8, ontology=1]
  - cpl_damping_tail                 UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - cpl_jwst_holdout                 UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
  - cpl_legacy_summary_domain        BLOCKED(IncompatibleConditioning): `legacy_step_flat` is conditioned on `najera_flat_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=1]
  - cpl_xcal_geometry                COMPARED(chi2.hi=4287291581929262776269234325741423822920171/87112285931760246646623899502532662132736 dimensionless (~49.215694))  [assumptions=8, ontology=1]
  - legacy_response                  UNASSESSED(NoCatalogueEntry): Matched DES and legacy rows, survey transfer column, selection and covariance  [assumptions=0, ontology=0]
  - union3_requires_standardisation  BLOCKED(IncompatibleConditioning): `union3_shape` is conditioned on `unity15_spline` requiring `calibration.unity15`, which the model does not grant  [assumptions=2, ontology=0]
  - union3_scale_degeneracy          CONDITIONAL(ReviewedAnalytic): every output is invariant under the declared scaling  [assumptions=0, ontology=0]
  - union3_smooth_reference          COMPARED(chi2=[536982417251589712063/18446744073709551616, 536982417251613648327/18446744073709551616] (~[29.109875, 29.109875]))  [assumptions=3, ontology=1]
  - union3_wrong_shape               CONFLICT(DeclaredBudgetExceeded): chi2 = [5451416476873621656441/18446744073709551616, 2725708238437158161275/9223372036854775808] lies outside the declared acceptance budget  [assumptions=8, ontology=1]
