# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-d15bea525857f8270923036a9945a8214b7785a5988fc70d03a029c5604a9a5a`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `5690af5971a089443d86eb38dee07cb8b7b92ccb8cfc4a0806215b5fa14574a4`
- Inputs SHA-256: `702e8587c59e879a5852ced4c7b30804bcb2c3c917073f5e0afac8124b961907`
- Body SHA-256: `eaf739a234539e6e3969a9f07f05f0edb2a48e4d11b08821a530a799096161a6`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=12, price=20
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=248792363437424576344965017226523585987/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1106998872082430873361018652070773284196521/174224571863520493293247799005065324265472 dimensionless (~6.353862))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=4938476402013111714911639388919373575216745904299302881182931105216989907072037150290933004602345064667885757771647367127058737896113904649/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 dimensionless (~4.938476))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=65, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=183358442572162461744705519930357967623153642352849/659959333107235849001351432273446551063382038937600 dimensionless (~0.277833))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
