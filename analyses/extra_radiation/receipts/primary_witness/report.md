# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-686d0349666a986d97a570baa83700f8a7685a549376ff76b93f6363d1020e30`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `dc50b1779d9eb801dcea7d2b59e33c19b1e11ca406d6d06d6a817f914b84c043`
- Inputs SHA-256: `03b678a0684870b73bc5be79efd0bf5f69759d2e2f726bb44b632f550aec431c`
- Body SHA-256: `37719ad3cb6c07df762550d48f89401ece0a74300aa8473d8a39823fa13e6f37`

## Experiment `primary_witness`

Theory `extra_radiation`.
Published fit `act_neff`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `530ee53f285d37cd8ae0f332119691b3eadee09382da154bd978f49b05a65e6d`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation  fixed_slice`
- fixed `b = 0.02235638308`
- fixed `cdm = 0.1146573917`
- fixed `little_h = 0.6686827166`
- fixed `neff = 2.833508707`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.45765622 mag`
- proposed `delay = 0.3 Gyr`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=6`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=13, price=19
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=19  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=4  met

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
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
| `open_premises` | 6 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=320864904811078398385454757271635217979/2722258935367507707706996859454145691648 dimensionless (~0.117867))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=141411070341426096480403840068720096717399047/22300745198530623141535718272648361505980416 dimensionless (~6.341092))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=216648266613881678823908608914307691151/170141183460469231731687303715884105728 dimensionless (~1.273344))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=64, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.thermal_relic

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=13026398232562276955421491668346961085546875/100701802537114845123497227824927757425442816 dimensionless (~0.129356))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8808718539740927/281474976710656, 4404359269870539/140737488355328] (~[31.294855, 31.294855]))  by consistency_graph  [assumptions=10, ontology=1]
