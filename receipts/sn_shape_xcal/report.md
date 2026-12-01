# Plumb Receipt: `ladder/sn_shape_xcal.plumb`

- Attempt: `attempt-101fd90f8edf`
- Target: `ladder/sn_shape_xcal.plumb`
- IR SHA-256: `101fd90f8edfd90c17264b98e2a1d94885d7c47d8c283e5aa987bf014109657c`
- Inputs SHA-256: `a320a334901ae197e9eaf07e24b78724676608f5439019b0d133e16e1c2a7216`
- Body SHA-256: `31d1941a4030e161713f01ca593c46e53a62b71a579b23ab3a49b099819b811c`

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

  - cpl_common_geometry              COMPARED(chi2.hi=4939989517643454173327847099673150211277291/87112285931760246646623899502532662132736 dimensionless (~56.708299))  [assumptions=8, ontology=1]
  - cpl_damping_tail                 UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - cpl_jwst_holdout                 UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
  - cpl_legacy_summary_domain        BLOCKED(IncompatibleConditioning): `legacy_step_flat` is conditioned on `najera_flat_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=1]
  - cpl_xcal_geometry                COMPARED(chi2.hi=4939989517643454173327847099673150211277291/87112285931760246646623899502532662132736 dimensionless (~56.708299))  [assumptions=8, ontology=1]
  - legacy_response                  UNASSESSED(NoCatalogueEntry): Matched DES and legacy rows, survey transfer column, selection and covariance  [assumptions=0, ontology=0]
  - union3_requires_standardisation  BLOCKED(IncompatibleConditioning): `union3_shape` is conditioned on `unity15_spline` requiring `calibration.unity15`, which the model does not grant  [assumptions=2, ontology=0]
  - union3_scale_degeneracy          CONDITIONAL(ReviewedAnalytic): every output is invariant under the declared scaling  [assumptions=0, ontology=0]
  - union3_smooth_reference          COMPARED(chi2=[536982417251589712063/18446744073709551616, 536982417251613648327/18446744073709551616] (~[29.109875, 29.109875]))  [assumptions=3, ontology=1]
  - union3_wrong_shape               CONFLICT(DeclaredBudgetExceeded): chi2 = [5451416476873621656441/18446744073709551616, 2725708238437158161275/9223372036854775808] lies outside the declared acceptance budget  [assumptions=3, ontology=1]
