# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-810eb288f74f7676fcedbb3f4a8cee24d4a93f610a9f703e109ba2272c0f057c`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `1eb98310bc4e0ad986a4f0933cb1e031c6cfbef3e73f58fb006635b1c7cb2c96`
- Inputs SHA-256: `21ddceb59b6be1fe8ad968be4509327b96647a9c1817e324c328883148bd090c`
- Body SHA-256: `9c16c92e2f9cc2f507384d2b0662512d8341b7f2b1382ad5d1193d504f46fda0`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `uncovered`, `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 2 |
| `conflict` | 1 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=287360544608071418463164531314117975057/170141183460469231731687303715884105728 dimensionless (~1.688953))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=30, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8592916934932619/144115188075855872, 8592916934933369/144115188075855872] (~[0.059625, 0.059625]))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=7, ontology=1]
