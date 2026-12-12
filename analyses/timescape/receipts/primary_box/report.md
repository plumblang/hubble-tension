# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2d71a597e6745ca00d32cd693fdb4b624ffa10310261fae5cff1736bd64996d3`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `bb4b5bfc79af7a26890723543091ac7bda6be02b3bd270bd7f9a6898d7155f10`
- Inputs SHA-256: `45feb72fdc19b10cc14d83617bf0b15ca0e56a86776c50afc6b271fe26c426a0`
- Body SHA-256: `cb906795c78ae9a353bce6577d27f7c87dfd85eed87c36d729c7aef61471d57f`

## Experiment `primary_box`

Theory `timescape`.
Unfixed coordinates `F`, `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  declared_domain`
- profiled `F in [0.5, 0.799]`
- profiled `H_bare in [40 km/s/Mpc, 65 km/s/Mpc]`
- profiled `M_B in [-19.8 mag, -18.8 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- missing premises `calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.stellar_clock, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `compared` | 4 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 3 |
| `tested_domain` | 11 |

Open premises: `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=140700841990732059967593279840455116667/85070591730234615865843651857942052864 dimensionless (~1.65393))  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[834557869039764251175/18446744073709551616, 104319733635870069463/2305843009213693952] (~[45.241473, 45.241473]))  by consistency_graph  [assumptions=25, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6491381074259777/2251799813685248, 3245690537129905/1125899906842624] (~[2.882752, 2.882752]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[591476651893183/17592186044416, 4731813215362031/140737488355328] (~[33.621555, 33.621555]))  by consistency_graph  [assumptions=6, ontology=1]
