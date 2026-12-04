# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-668f87375583cba34df3049eaf2e3361d5f0613cb4c424a27ae5f3ec56ce4611`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `86303fc598f942af8ebb85af08012a96edd367c2c89f7db93cde2d7788f71779`
- Inputs SHA-256: `00e2cdf573d5f59e2296c3e64231765a343b5c70b25485fbeaff4af52a3495a8`
- Body SHA-256: `57f99b9b4e3bb3f0efe09137cd99fbc668c6cc340ea595bd6de6b1c00bac4e57`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 3 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=281401683981464119935186559680910233307/170141183460469231731687303715884105728 dimensionless (~1.65393))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=25, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6491381074259777/2251799813685248, 1622845268565083/562949953421312] (~[2.882752, 2.882752]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[591476651893183/17592186044416, 4731813224138665/140737488355328] (~[33.621555, 33.621555]))  [assumptions=6, ontology=1]
