# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-64fb684df654b4d8521c2bc1305f49cf33e2f34dd2289d56c51dd99669153bd2`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d6a2f010f772bb9431bdb1ccf32f60c6d080bcc5fdadd31c44f68a88a1c875e9`
- Inputs SHA-256: `33058a07508387747c4aa1e65c66c284366b91755cbd0537904c43f49b1adaed`
- Body SHA-256: `22df91c42686eff3f0a46a80398a45d4e8098d89c6c10d2f7a4176fb43bd37a5`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=15, candidate_assumptions=9, price=103
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=426506026123178851659065303108472054433/1361129467683753853853498429727072845824 dimensionless (~0.313347))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2194870494603446114630523290892250685437905/348449143727040986586495598010130648530944 dimensionless (~6.298969))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=48, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6330972640299955/4611686018427387904, 3165486320150253/2305843009213693952] (~[0.001373, 0.001373]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2322561691889969/70368744177664, 4645123383780855/140737488355328] (~[33.005587, 33.005587]))  [assumptions=11, ontology=1]
