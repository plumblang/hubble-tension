# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-4e98572cb107f70bb550f0e390656bd304fc9b302196c87ce418cfad64d75821`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `b70b3ae0c8d7265a4016c19733dce63f20d4f7dfe9b6495f71b72c5ea5b9ed7c`
- Inputs SHA-256: `a337097568aaf8f07a34a1a8084add9a792ab843a88cfc30bc2b4e85467f2ba6`
- Body SHA-256: `e9b3cc292086ae5a7640060ba9a0494a7e961bad8247289f7eef719300f12b2d`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=22, candidate_assumptions=1, price=31
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_cepheid_distances, calibration.pantheon_disjoint, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

11 open: broken_premise=8  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::age / valcin_2026_gc_age` | `calibration.cluster_clock` | supply a reviewed bridge granting `calibration.cluster_clock` for `valcin_2026_gc_age` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | supply a reviewed bridge granting `calibration.cc_bc03`, `regime.stellar_clock` for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | supply a reviewed bridge granting `calibration.primordial_deuterium_fit` for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | supply a reviewed bridge granting `calibration.primordial_helium_fit` for `aver_2021_yp` |
| `broken_premise` | `std.cosmology.expansion::ladder / pantheon_plus_calibrator_mb` | `calibration.pantheon_cepheid_distances`, `calibration.sn_standardization` | supply a reviewed bridge granting `calibration.pantheon_cepheid_distances`, `calibration.sn_standardization` for `pantheon_plus_calibrator_mb` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | supply a reviewed bridge granting `calibration.pantheon_disjoint` for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 8 |

- Assumptions: 0 discharged, 3 postulates, 17 calibration floor, 3 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=3, ontology=1]
