# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-2b4687b00baeb3028aeb0065bf384989e8e27db7cd75b9ee614ee2a7ed3d8883`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `6f71e1f8ca108e22185d1e7ec1daef90b7ca6b3c41f35a327fb1d707629b5dbd`
- Inputs SHA-256: `da4fbb8704a2056ec44bf18b0f87026348139e607c9c0c2589f933f6e0178543`
- Body SHA-256: `24a7b5b6c3a500ccc59f64f88a0e297662e293c6a4cb6c004856e57d41b55e17`

## Experiment `shoes_at_claim`

Theory `early_dark_energy_shoes`.
Published fit `poulin`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy_shoes  declared_domain`
- singletons `b = 0.02285`
- singletons `bc = 0.15505`
- singletons `f_c = 0.133`
- singletons `little_h = 0.7249`
- singletons `log_zc = 3.563`
- singletons `theta_i = 2.716`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- unprobed `delay`
- missing premises `calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_disjoint, ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.stellar_clock, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=1, numeric_literals=16, dropped_assumptions=15, candidate_assumptions=5, price=32
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=32  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

## Open Goals

10 open: broken_premise=5  unproved_assumption=5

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
| `empirical_floor` | 18 |
| `open_premises` | 5 |
| `tested_domain` | 23 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=118453155603178864460584594267535757393/42535295865117307932921825928971026432 dimensionless (~2.78482))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[56871625244669579657/18446744073709551616, 28435812622334789829/9223372036854775808] (~[3.083017, 3.083017]))  by consistency_graph  [assumptions=19, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=202942142237816362588415368834420287301/680564733841876926926749214863536422912 dimensionless (~0.298197))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=1]
