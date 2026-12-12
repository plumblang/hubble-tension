# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-3f06fef123c5a26352185ba3c09015911e5cb813bdc4bc02bf53e8ab0856876c`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `5d22c4ec060102488d63b2dac3bf908f77d3346924de141e0b6a5ce33fabf80a`
- Inputs SHA-256: `19aa69e2c1678ddec724a73acab53d4205c79ab734cdaddbdefe002416b5085e`
- Body SHA-256: `41721241df2867d091ce8b46be4d435a214667d463d98ce8432a38f13b4db27c`

## Experiment `primary_box`

Theory `screened_fifth_force`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `x`.

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `accommodation`
- domain `screened_fifth_force  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- profiled `x in [0, 0.35]`
- witness `verified assignment in std.cosmology.expansion::global_joint`
- verified `M_B = -874679804640424541/45035996273704960 mag`
- verified `b = 506103371519650857/22517998136852480000`
- verified `bc = 31800488055719579/225179981368524800`
- verified `delay = 18015602386353373/90071992547409920 Gyr`
- verified `little_h = 30610742101005969/45035996273704960`
- verified `x = 4878501634241893/180143985094819840`
- premises `open=11`
- baseline `flat_lcdm_background  accommodation`
- readers `x  [pantheon_plus_calibrator_mb]`
- core `pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed`
- accommodated `x`
- relabeled `calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=7  met
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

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
| `compared` | 9 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 20 |
| `open_premises` | 11 |
| `tested_domain` | 24 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067112237335525298757107029637551/340282366920938463463374607431768211456 dimensionless (~1.219934))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4513054360142477497442859862012453711296339/696898287454081973172991196020261297061888 dimensionless (~6.475915))  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=7, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[559146580428171151813/9223372036854775808, 1118293160856342303629/18446744073709551616] (~[60.622794, 60.622794]))  by consistency_graph  [assumptions=58, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8636137871882837/18014398509481984, 2159034467970721/4503599627370496] (~[0.479402, 0.479402]))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8944424206004169/281474976710656, 279513256437635/8796093022208] (~[31.776978, 31.776978]))  by consistency_graph  [assumptions=7, ontology=1]
