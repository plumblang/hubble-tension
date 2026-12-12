# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-fbe45ef918938aa0d4f169236f1459b6586e421c52a7707b898b112ccfa3ddb4`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `a0c0b779bbc585541c79db8457c5bc555886154c5d8c14971a09d89df2bc405a`
- Inputs SHA-256: `3a0b67a74aa00fcf20cca5eb2024afcfe53400c01121b2927ece9b31e97d8efd`
- Body SHA-256: `23b5dc6256a48941499aabcf8ea52c0c2989d3b0a8b24667bbdfef73b7b8b40a`

## Experiment `primary_witness`

Theory `sign_switching_vacuum_at_claim`.
Published fit `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `8bc43c9503ce14b2c512911cff2201955b7353e4ca52a8738480ed3af9c81bd6`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum_at_claim  declared_domain`
- singletons `b = 0.02238001`
- singletons `cdm = 0.1190285`
- singletons `little_h = 0.6882524`
- singletons `mass_coordinate = 0.003143434 eV`
- singletons `zt = 3.447022`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.39876 mag`
- proposed `b = 0.02238001`
- proposed `cdm = 0.1190285`
- proposed `delay = 0.3 Gyr`
- proposed `little_h = 0.6882524`
- proposed `mass_coordinate = 0.003143434 eV`
- proposed `zt = 3.447022`
- missing premises `regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=10`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=99, dropped_assumptions=3, candidate_assumptions=23, price=104
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=104  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

## Open Goals

11 open: broken_premise=1  unproved_assumption=10

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 20 |
| `open_premises` | 10 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.cand.thermal_neutrinos`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=186461179735212515473149310298174921073/340282366920938463463374607431768211456 dimensionless (~0.54796))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1096848716892322444700647747350211757876637/174224571863520493293247799005065324265472 dimensionless (~6.295603))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=256774599620481440582542886360255763983154296875/205523667749658222872393179600727299639115513856 dimensionless (~1.249368))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=5762520008528586042656638026529808772787/2722258935367507707706996859454145691648 dimensionless (~2.116816))  by consistency_graph  [assumptions=19, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=87, ontology=3]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.mirror_vacuum

- ontology.cold_dark_matter

- regime.cand.thermal_neutrinos

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.mass_coordinate

- std.cosmology.expansion::global_joint::box.zt

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10095235412972966067651779119743842581/42535295865117307932921825928971026432 dimensionless (~0.237338))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=18, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2316150401960865/70368744177664, 4632300803921811/140737488355328] (~[32.914477, 32.914477]))  by consistency_graph  [assumptions=13, ontology=2]
