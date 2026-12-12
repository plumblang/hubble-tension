# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-c5fb88d557845e2b277cd37dbe45d01d38e6c46c737747a50dde95c91ca51d4d`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `e567c05ad256df3ae6cc91426f74d9b35fa7f9adb9bc9c2c7e2ce537dcf927c6`
- Inputs SHA-256: `fc634fcde58cf7dd4478924789e2188a72625f7bc449b36913536eb84e39c5ab`
- Body SHA-256: `790865449bf70cae326c943e96b971f18bbf3b3b34f0cdd374d5e0e22b9e61e5`

## Experiment `parthenope_at_claim`

Theory `cold_nede_parthenope`.
Published fit `cold_nede`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `6dde9c0f4ae09cc1ac9d94334ba0228542682469095daefcf7cb086d9535eb98`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `cold_nede_parthenope  fixed_slice`
- fixed `b = 0.02296635`
- fixed `bc = 0.15353455`
- fixed `f_nede = 0.1296225`
- fixed `little_h = 0.7146053`
- fixed `log_mass = 2.574423`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.31561664 mag`
- proposed `delay = 0.2 Gyr`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::deuterium, std.cosmology.expansion::global_joint`
- premises `open=9`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=13, dropped_assumptions=9, candidate_assumptions=13, price=25
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=25  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

## Open Goals

11 open: broken_premise=2  unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_acoustics` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_late` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 9 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.cand.nede_acoustics`, `regime.cand.nede_late`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.pisanti_2021_standard_fit`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=140160993094117634335151026831178536223/21267647932558653966460912964485513216 dimensionless (~6.590338))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1189054966114767624401506925446967130896729/174224571863520493293247799005065324265472 dimensionless (~6.824841))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 21196374177448321931439794153872627898751627892730719184393477933052332192085921546836401/1474560000000000000000000000000000000000000000000000000000000000000000000000000000000000  by consistency_graph  [assumptions=11, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.cold_nede

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::deuterium::box.b

  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [cooke_2018_dh]: cooke_2018_dh exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=74, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.cold_nede

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::global_joint::box.b

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 5531872306641899/1125899906842624] (~[4.91329, 4.91329]))  by consistency_graph  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139631/140737488355328, 2273152213069855/70368744177664] (~[32.303436, 32.303436]))  by consistency_graph  [assumptions=12, ontology=1]
