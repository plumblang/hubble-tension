# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-49f23dd7b2964bb4e35ed26635424e3b31e0e26913ecb171b5276767ec035162`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `97ed7446a369337b0ce995b2ef564406f844f5eefc8c7d57a672cdd55c85d997`
- Inputs SHA-256: `e0dfe18092758c7ebc883623bef508964d1149f609b9f265726b995339292a97`
- Body SHA-256: `758db4df2a6e7c99d767511e795be721dcef2b0ef1f5e524f4f001008c2871e0`

## Experiment `fluid_calibrated`

Theory `interacting_fluid_calibrated`.
Published fit `worldcup_ide_ab`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `interacting_fluid_calibrated  declared_domain`
- singletons `b = 0.0224221`
- singletons `little_h = 0.6932967`
- singletons `xi = -0.07794967`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=257, dropped_assumptions=11, candidate_assumptions=14, price=270
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=270  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 4 |
| `tested_domain` | 22 |

Open premises: `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=150134163672896684406943086777172573363/340282366920938463463374607431768211456 dimensionless (~0.441205))  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=141766706987361303055524303053174022455274099/22300745198530623141535718272648361505980416 dimensionless (~6.357039))  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=252849822399694921137278726129432943079/340282366920938463463374607431768211456 dimensionless (~0.743059))  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=41, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cc_bc03

- calibration.cluster_clock

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.interacting_fluid

- ontology.cold_dark_matter

- regime.stellar_clock

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.xi

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=330145621504853074064701654217281531263/1361129467683753853853498429727072845824 dimensionless (~0.242553))  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[162525340362489/4398046511104, 5200810891599737/140737488355328] (~[36.953984, 36.953984]))  by consistency_graph  [assumptions=11, ontology=2]
