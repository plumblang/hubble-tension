# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-33afea8069197b7f973826d623d6a8b8c0eb476aeae7a6118e5db45fbac2b37e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `4f012629e35fd167aefcfd84176adfc97e11c637f632bec14fce61759323b8e9`
- Inputs SHA-256: `a3e36a777a0ce97e2b534f51ac356cd30d247768d470789561f58d3052a7380a`
- Body SHA-256: `4b4d09f6d48344fcdd7bb4100fab46302b435eafc78cd1c669fb6ab857443034`

## Experiment `shoes_parthenope_at_claim`

Theory `early_dark_energy_shoes_parthenope`.
Published fit `poulin`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy_shoes_parthenope  declared_domain`
- singletons `b = 0.02285`
- singletons `bc = 0.15505`
- singletons `f_c = 0.133`
- singletons `little_h = 0.7249`
- singletons `log_zc = 3.563`
- singletons `theta_i = 2.716`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- unprobed `delay`
- missing premises `calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_disjoint, ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.stellar_clock, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::deuterium, std.cosmology.expansion::global_joint`
- premises `open=6`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=1, numeric_literals=14, dropped_assumptions=15, candidate_assumptions=5, price=30
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=30  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

## Open Goals

11 open: broken_premise=5  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::age / valcin_2026_gc_age` | `calibration.cluster_clock` | grant `calibration.cluster_clock` through a reviewed prediction or rule for `valcin_2026_gc_age` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | grant `calibration.cc_bc03`, `regime.stellar_clock` through a reviewed prediction or rule for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` | `RegimeApproximation` | — |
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
| `empirical_floor` | 18 |
| `open_premises` | 6 |
| `tested_domain` | 23 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.pisanti_2021_standard_fit`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 14332221766329581282116830677198155734737528161/1474560000000000000000000000000000000000000000  by consistency_graph  [assumptions=5, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::deuterium::box.b

  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [cooke_2018_dh]: cooke_2018_dh exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=20, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::global_joint::box.b

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=202942142237816362588415368834420287301/680564733841876926926749214863536422912 dimensionless (~0.298197))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=1]
