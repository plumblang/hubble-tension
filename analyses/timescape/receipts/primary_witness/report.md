# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2f3aa59eb6e067d36912c1304fbe93ca5d62a550456a5164be74a50a11974d20`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `3d82de035bbde78d2b8a47dfb8862683cc6aee5d195a13ea5a92aefa5bb15888`
- Inputs SHA-256: `4c332ddb3db5d102da541e19c63256e9c7268941505f30617a2250d320acc3c9`
- Body SHA-256: `1ec797ff45ebdc952bd5f72bbb9af94fa7d21c1edae8f3c54105c4104e10606d`

## Experiment `primary_witness`

Theory `timescape`.
Published fit `lane_timescape`.
Unfixed coordinates `H_bare`, `M_B`, `delay`.
Witness SHA-256 `46b0b9e9091d82204425eeffd3d6b5f5df6f9d95300962da5ec0dcc6849b1c61`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  fixed_slice`
- fixed `F = 0.675`
- profiled `H_bare in [40 km/s/Mpc, 65 km/s/Mpc]`
- profiled `M_B in [-19.8 mag, -18.8 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `H_bare = 59.2317789971 km/s/Mpc`
- proposed `M_B = -19.2415332419 mag`
- proposed `delay = 0.3 Gyr`
- missing premises `calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.stellar_clock, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint, std.cosmology.expansion::sn_shape`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=17, candidate_assumptions=6, price=42
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=42  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=4  met

## Open Goals

8 open: broken_premise=5  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | grant `calibration.cc_bc03`, `regime.stellar_clock` through a reviewed prediction or rule for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | grant `calibration.primordial_deuterium_fit` through a reviewed prediction or rule for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | grant `calibration.primordial_helium_fit` through a reviewed prediction or rule for `aver_2021_yp` |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 2 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 3 |
| `tested_domain` | 36 |

Open premises: `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=287360544608071418463164531314117975057/170141183460469231731687303715884105728 dimensionless (~1.688953))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=30, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8592916934932619/144115188075855872, 4296458467466331/72057594037927936] (~[0.059625, 0.059625]))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=7, ontology=1]
