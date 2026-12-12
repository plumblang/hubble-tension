# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-c03a5bfdef4ae8a70e456c99d25b751cef2a5a05a5bed5868c2e6481f71e8fac`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `7b0bc85c3b655743e95518904b1f163bc8a765315ea440aa5174fe25fb09b2fa`
- Inputs SHA-256: `aa914de2f8fe5c5b971f62be992e1e56f5e854aedbb133a63986c395eb4ba8e8`
- Body SHA-256: `164c331c3d6a00149d0f90b01b9f2a6d9090621ddf67cce9e1f2117df4ad75c8`

## Experiment `primary_witness`

Theory `late_g_transition`.
Unfixed coordinates `M_B`.
Witness SHA-256 `f7de89f9fbda0057f184899be524a183b53673a9bc0a1572019672da0ccd5373`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  fixed_slice`
- fixed `little_h = 0.6736`
- fixed `om = 0.3153`
- fixed `prior_g = 0.88`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- proposed `M_B = -19.244 mag`
- missing premises `calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_cepheid_distances, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, calibration.sn_standardization, ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.stellar_clock, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=20, candidate_assumptions=4, price=26
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=26  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=4  met

## Open Goals

12 open: broken_premise=7  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::age / valcin_2026_gc_age` | `calibration.cluster_clock` | grant `calibration.cluster_clock` through a reviewed prediction or rule for `valcin_2026_gc_age` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | grant `calibration.cc_bc03`, `regime.stellar_clock` through a reviewed prediction or rule for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | grant `calibration.primordial_deuterium_fit` through a reviewed prediction or rule for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | grant `calibration.primordial_helium_fit` through a reviewed prediction or rule for `aver_2021_yp` |
| `broken_premise` | `std.cosmology.expansion::ladder / pantheon_plus_calibrator_mb` | `calibration.pantheon_cepheid_distances`, `calibration.sn_standardization` | grant `calibration.pantheon_cepheid_distances`, `calibration.sn_standardization` through a reviewed prediction or rule for `pantheon_plus_calibrator_mb` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 7 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 17 |
| `open_premises` | 5 |
| `tested_domain` | 32 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.chandrasekhar_luminosity`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2806128133430255/70368744177664, 5612256266860619/140737488355328] (~[39.877479, 39.877479]))  by consistency_graph  [assumptions=9, ontology=1]
