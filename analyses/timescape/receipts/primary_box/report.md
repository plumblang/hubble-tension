# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5063f2e5cc6666e3a812e3753fc6630a20dfb406c378b777a044a3a718e30e0f`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `8ee5d73021396f63ef51c3e0aacb2a58ddacdf4aa1a611d18d78eaaa650449da`
- Inputs SHA-256: `44a120f1ba0511428e0cc25b7a87e2d565e87fd0bf7cbe75c0a7c8057923785e`
- Body SHA-256: `f450c4afeac1580d7461d75505e1552c351cab70a6cade29b334f92f39050c2e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=281401683981464119935186559680910233307/170141183460469231731687303715884105728 dimensionless (~1.65393))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[834557869039764251177/18446744073709551616, 834557869086960555703/18446744073709551616] (~[45.241473, 45.241473]))  [assumptions=25, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6491381074259777/2251799813685248, 1622845268565083/562949953421312] (~[2.882752, 2.882752]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[591476651893183/17592186044416, 4731813224138665/140737488355328] (~[33.621555, 33.621555]))  [assumptions=6, ontology=1]
