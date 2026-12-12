# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-9bf07a6bd1143dee28917b226ea5d5936c990cdc48fc83dc496f5bb167075cd0`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `2c6798762fae20170691ee6222d1c2122344cfb8df68779369e943225a9dc377`
- Inputs SHA-256: `514dbe0e0771280cf36260a56a7e2db581ae681467a1e34e5ca12581c7e75889`
- Body SHA-256: `9d93f0dd95ed9baa224ad682e18ed766ab05a902f94d9ce468637463795d9f10`

## Experiment `fixed_pantheon_template`

Theory `cepheid_crowding_fixed_pantheon_template`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `sigma8`.
Witness SHA-256 `1f3669700cbe783b588d4b9c8739731737d4ea8e9142fd369671f2de9d0fe38e`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- Also: `accommodation`
- empirical `agreement`
- scope `complete`
- surplus `accommodation`
- domain `cepheid_crowding_fixed_pantheon_template  fixed_slice`
- fixed `fraction = 1`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- profiled `sigma8 in [0.7, 0.88]`
- proposed `M_B = -19.408 mag`
- proposed `b = 0.022389`
- proposed `bc = 0.13983`
- proposed `delay = 0.25 Gyr`
- proposed `little_h = 0.68339`
- proposed `sigma8 = 0.8`
- witness `verified assignment in std.cosmology.expansion::global_joint`
- verified `M_B = -2426/125 mag`
- verified `b = 22389/1000000`
- verified `bc = 13983/100000`
- verified `delay = 1/4 Gyr`
- verified `fraction = 1`
- verified `little_h = 68339/100000`
- verified `sigma8 = 4/5`
- unused `sigma8`
- premises `open=12`
- baseline `flat_lcdm_background  accommodation`
- readers `fraction  [pantheon_plus_calibrator_mb]`
- readers `sigma8  []`
- core `pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed`
- accommodated `fraction`
- relabeled `calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=6, price=6
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=6  met
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

## Open Goals

12 open: unproved_assumption=12

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.fixed_pantheon_crowding_template` | `RegimeApproximation` | — |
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
| `compared` | 9 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 19 |
| `open_premises` | 12 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.cand.fixed_pantheon_crowding_template`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250332641625451829110080657465370424437/2722258935367507707706996859454145691648 dimensionless (~0.091958))  by consistency_graph  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065711077556857105277996669355/21267647932558653966460912964485513216 dimensionless (~11.58979))  by consistency_graph  [assumptions=17, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273472491839812520992229446104494397612047/43556142965880123323311949751266331066368 dimensionless (~6.27862))  by consistency_graph  [assumptions=11, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  by consistency_graph  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[135374691398003549967/2305843009213693952, 1082997531184028399739/18446744073709551616] (~[58.709414, 58.709414]))  by consistency_graph  [assumptions=96, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  by consistency_graph  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 417922432431855/281474976710656] (~[1.484759, 1.484759]))  by consistency_graph  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[596569465501225/17592186044416, 4772555724009879/140737488355328] (~[33.911048, 33.911048]))  by consistency_graph  [assumptions=10, ontology=0]
