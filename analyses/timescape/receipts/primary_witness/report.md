# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-a6b730e168e0928407dc8eb2123acc36d35fab77d00533dbd2d08447f7aa4bf2`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `65c19543b744bc64e000642c63267a04cdcda50ffdd5ff4ca3a743334b73a15d`
- Inputs SHA-256: `eeb34e7b89d40d8a646c1ab4df55eab7a5f46ac830d78dbcbbb029f441b91517`
- Body SHA-256: `c8bdece4e1a96e099e6cd371a94898acb9521fcbd24f352ba00304074b7cc139`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=17, candidate_assumptions=6, price=43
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=408181628350526339103425190499725043991/170141183460469231731687303715884105728 dimensionless (~2.399076))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=30, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2321010032893627/144115188075855872, 2321010032893833/144115188075855872] (~[0.016105, 0.016105]))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2485008660421827/70368744177664, 621252165772605/17592186044416] (~[35.314097, 35.314097]))  [assumptions=7, ontology=1]
