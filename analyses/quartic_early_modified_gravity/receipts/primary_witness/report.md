# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-7f841ff3f8d821271d49974ed1f7627581b9ce3b7097fef30bfacfd036c39e12`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `8836e1202192e64741b76464172bd822030313c2785de1f204bce5a59ed0fdc2`
- Inputs SHA-256: `0db474a65ec775d4bfc9271924b6fadf00982fecef89498027c917ed7e7e4f1f`
- Body SHA-256: `badf446ab723ae9a408259acfb47589e775d05afffde1439f5255407d8256799`

## Experiment `primary_witness`

Theory `quartic_early_modified_gravity_at_claim`.
Published fit `world_cup_emg_a`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `ff4f58c607d64eb5b91ac8e3ca7594e1655487c27e55fe45219132458aea024b`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity_at_claim  declared_domain`
- singletons `b = 0.02249288`
- singletons `cdm = 0.1221721`
- singletons `initial_coupling = 0.01403294`
- singletons `initial_field = 0.3522756`
- singletons `little_h = 0.6963271`
- singletons `log_potential_scale = 2.530718`
- singletons `neutrino_mass = 0.001031264 eV`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.37297957 mag`
- proposed `b = 0.02249288`
- proposed `cdm = 0.1221721`
- proposed `delay = 0.3 Gyr`
- proposed `initial_coupling = 0.01403294`
- proposed `initial_field = 0.3522756`
- proposed `little_h = 0.6963271`
- proposed `log_potential_scale = 2.530718`
- proposed `neutrino_mass = 0.001031264 eV`
- missing premises `calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=27, dropped_assumptions=13, candidate_assumptions=16, price=42
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=42  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

## Open Goals

11 open: broken_premise=4  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | grant `calibration.primordial_deuterium_fit` through a reviewed prediction or rule for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | grant `calibration.primordial_helium_fit` through a reviewed prediction or rule for `aver_2021_yp` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.classig_output` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.emg_distance` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.emg_stars` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 81 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.classig_output`, `regime.cand.emg_distance`, `regime.cand.emg_stars`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2=1237562041/625000000 dimensionless (~1.980099))  by consistency_graph  [assumptions=15, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=16, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8859401116963307516116141690371138724025965/1393796574908163946345982392040522594123776 dimensionless (~6.356309))  by consistency_graph  [assumptions=16, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=66, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.quartic_emg

- regime.cand.emg_distance

- regime.cand.emg_stars

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=19, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2313829528201753/70368744177664, 4627659056403587/140737488355328] (~[32.881495, 32.881495]))  by consistency_graph  [assumptions=15, ontology=1]
