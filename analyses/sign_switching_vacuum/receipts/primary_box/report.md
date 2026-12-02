# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-37891e5d51d39ebfefa17bf8ee8c299326ca70b59ab44db8669df6f75c4ab9d1`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `795f455b87a9d2212d4a5562a9094f8992ed94632a713426aa484163cfdbd8aa`
- Inputs SHA-256: `197ddd733192ee6ba075e4ee24c8cd2427e2e617981d205e875f1f262ebfa380`
- Body SHA-256: `b1636870c92a6de2ebe4dedc1ba2eb35f0dfa400845b2ff7985ed1bc6880c5b3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=15, candidate_assumptions=9, price=119
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.pantheon_disjoint, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 6 |
| `compared` | 2 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168946274768600690716788142582801713941/85070591730234615865843651857942052864 dimensionless (~1.985954))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=28, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=12, ontology=2]
