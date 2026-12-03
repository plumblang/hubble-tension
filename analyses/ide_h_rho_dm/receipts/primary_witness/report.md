# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-dece9b1927038dae8fd0922138e8b957f637dc1f0ede4f2e05b8f8c784a56731`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `ac92345071ee8cf896547b9a879b09b888caae4c26ed45f0dfa6d7241871438f`
- Inputs SHA-256: `81acc24c269a5ce72320e5e1a00e2740eed843c15642f34b7ead5e4db06e4e14`
- Body SHA-256: `2fa874632197f8570da57d1a003b6018dd924bc1ab69a2ebece2ecece9c3866f`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=86, dropped_assumptions=15, candidate_assumptions=9, price=103
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=426506026123178851659065303108472054433/1361129467683753853853498429727072845824 dimensionless (~0.313347))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2194870494603446114630532406173650491191429/348449143727040986586495598010130648530944 dimensionless (~6.298969))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=47, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6330972640299955/4611686018427387904, 3165486320150253/2305843009213693952] (~[0.001373, 0.001373]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2322561691889969/70368744177664, 4645123383780855/140737488355328] (~[33.005587, 33.005587]))  [assumptions=11, ontology=1]
