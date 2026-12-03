# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-7fc1d4ba452a8ee0c368692acd256902a6bea282dfcc3f275e36821b9cbd6b35`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `a59b6e4570152521dc87699717fa3591ef120c48cdf34285bcd151a44d85b409`
- Inputs SHA-256: `a5887c178e1407ec3a45585ac242c2c6a0d0e68f4d267007f33480647c64a0a0`
- Body SHA-256: `7c814e64f69b6aa382633f15a1e2948216c66443cccdfcd2327b9f81dee1246e`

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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=25, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6491381074259777/2251799813685248, 1622845268565083/562949953421312] (~[2.882752, 2.882752]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[591476651893183/17592186044416, 4731813224138665/140737488355328] (~[33.621555, 33.621555]))  [assumptions=6, ontology=1]
