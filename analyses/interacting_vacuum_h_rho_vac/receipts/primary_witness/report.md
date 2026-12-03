# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-181e559895c7fb2e106a4cf48ae0c674f0c83bf8320a28a5005e96983c67c15e`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `a4cf5e3cff2dda954e51a98e1ec0e169a74b092efc85992b75b846f6b05015c7`
- Inputs SHA-256: `57c870567b1b4fe95f52f6140f9be6e11e101909ab4bbd58e95e5fb94bf6a220`
- Body SHA-256: `7f5f11f46b59085bce272edc2d05825503a8c47295cbed89f206db8f04b7e697`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=197, dropped_assumptions=11, candidate_assumptions=12, price=210
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=306926217722302972673261873090085321879/85070591730234615865843651857942052864 dimensionless (~3.6079))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8437524388127556881039559502979619400262293/1393796574908163946345982392040522594123776 dimensionless (~6.053627))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18276380476253781328848193244726071594532607808225/13153514735978126263833163494446547176903392886784 dimensionless (~1.389467))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=63, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9973083183447349735886977444152600046024438242503209/42240106472775199221694699998461102220948276290220100 dimensionless (~0.236105))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8350221915614943/281474976710656, 8350221915616773/281474976710656] (~[29.665948, 29.665948]))  [assumptions=13, ontology=2]
