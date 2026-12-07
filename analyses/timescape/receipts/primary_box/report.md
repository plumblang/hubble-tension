# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-3063cd8cf7b94d198b61c4bf32a6eb03368472c48bab6b3ddf637a93b8c0a0a9`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `f2cc5c3777248a11393fe445d399c11f238d74a73997e58fe880820e62d8b95d`
- Inputs SHA-256: `6235a3b3bc7445c57b66b3747828f7d4f92df5512cc1a0adff84bb1364e3ea74`
- Body SHA-256: `f6904abbf5a4731da6d8652e3c9dd1490110735c49124c416d2552c949ebeb66`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

8 open: broken_premise=5  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | supply a reviewed bridge granting `calibration.cc_bc03`, `regime.stellar_clock` for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | supply a reviewed bridge granting `calibration.primordial_deuterium_fit` for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | supply a reviewed bridge granting `calibration.primordial_helium_fit` for `aver_2021_yp` |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 4 |

- Assumptions: 0 discharged, 3 postulates, 19 calibration floor, 3 burn-down targets, 11 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=140700841990732059967593279840455116667/85070591730234615865843651857942052864 dimensionless (~1.65393))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[834557869039764251175/18446744073709551616, 104319733635870069463/2305843009213693952] (~[45.241473, 45.241473]))  [assumptions=25, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6491381074259777/2251799813685248, 1622845268565083/562949953421312] (~[2.882752, 2.882752]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[591476651893183/17592186044416, 4731813224138665/140737488355328] (~[33.621555, 33.621555]))  [assumptions=6, ontology=1]
