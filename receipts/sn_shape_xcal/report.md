# Plumb Receipt: `ladder/sn_shape_xcal.plumb`

- Attempt: `attempt-3f01a727fc4ce41f10892b1d4a9b21febde4891d86044d9a0edca46e3e13e7a1`
- Target: `ladder/sn_shape_xcal.plumb`
- IR SHA-256: `ed490e4ed0336a28333c3341ef09e9920e01f696b4469b4aaf5062178a142bd1`
- Inputs SHA-256: `4775f7ef88d20618bd0888a09a02d815bb20bdb5b33ba4806fe2b8c8fd4e2218`
- Body SHA-256: `fe626df98497d33b0badc3e9ca511a7e91f9b8afc416f777046a47005ae30b05`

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
