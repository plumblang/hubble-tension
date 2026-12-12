# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-866fc0ee4fa713bd40657a3b759a9e126f5c1ab7fd8c2ced87834170eb2c28c4`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `05320d3d2ae68daa07f2371c94ece02662b76fea56fac25d23ae29556b7a8d1d`
- Inputs SHA-256: `6504a02c6cfcd54e5d17e0de6e1f7781ba76faa5235185e00aead22e245a619e`
- Body SHA-256: `b8575552a96c3cfc1e1074f74e9480add1231f7e6d13e8401e76863262a05d2a`

## Experiment `primary_witness`

Theory `baseline_lcdm`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`.
Witness SHA-256 `3decd86becd107d43821e0d9881414a1a1043b4102af185bf849546247a1239f`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- empirical `conflict`
- scope `complete`
- surplus `not_assessed`
- domain `baseline_lcdm  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- proposed `M_B = -19.408 mag`
- proposed `b = 0.022389`
- proposed `bc = 0.13983`
- proposed `delay = 0.25 Gyr`
- proposed `little_h = 0.68339`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=11`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=6, price=2
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=2  met
  - std.cosmology.expansion  free_parameters <= 4  actual=0  met

## Open Goals

11 open: unproved_assumption=11

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.linearized_theta_star` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 20 |
| `open_premises` | 11 |
| `tested_domain` | 45 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250332641625451829110080657465370424437/2722258935367507707706996859454145691648 dimensionless (~0.091958))  by consistency_graph  [assumptions=9, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065711077556857105277996669355/21267647932558653966460912964485513216 dimensionless (~11.58979))  by consistency_graph  [assumptions=15, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273472491839812520992229446104494397612047/43556142965880123323311949751266331066368 dimensionless (~6.27862))  by consistency_graph  [assumptions=9, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  by consistency_graph  [assumptions=14, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=78, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.codata_2022

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  by consistency_graph  [assumptions=9, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[328250793833/18446744073709551616, 164125396917/9223372036854775808] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[596569465501225/17592186044416, 4772555724009879/140737488355328] (~[33.911048, 33.911048]))  by consistency_graph  [assumptions=8, ontology=0]
