# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-d2d32a2e9cd892252a053dd761d546797685e858944c78964528b232719c4c1f`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `feee778dcf1c92b91f8650ca4f73dd5c54bda64a867dc24aa38d46d3641976cd`
- Inputs SHA-256: `225a468b973cc3281b2dc4fb623d1c894b7f3c653abba93555e5ce318f82f66f`
- Body SHA-256: `428c1a4eef78ae776d8a72216ffd9df5f78bcad42103d67ed99c4ca89c2bf6eb`

## Experiment `primary_box`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `fraction`, `little_h`, `sigma8`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cepheid_crowding  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `sigma8, fraction`
- unused `sigma8`
- missing premises `calibration.pantheon_cepheid_distances`
- premises `open=12`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=5, price=7
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=7  met
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

## Open Goals

13 open: broken_premise=1  unproved_assumption=12

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::ladder / pantheon_plus_calibrator_mb` | `calibration.pantheon_cepheid_distances` | grant `calibration.pantheon_cepheid_distances` through a reviewed prediction or rule for `pantheon_plus_calibrator_mb` |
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
| `blocked` | 1 |
| `compared` | 8 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 18 |
| `open_premises` | 12 |
| `tested_domain` | 23 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.cand.fixed_pantheon_crowding_template`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067112237335525298757107029637551/340282366920938463463374607431768211456 dimensionless (~1.219934))  by consistency_graph  [assumptions=7, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4513054360142477497442859862012453711296339/696898287454081973172991196020261297061888 dimensionless (~6.475915))  by consistency_graph  [assumptions=6, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[546128250093786042853/9223372036854775808, 273064125046895462643/4611686018427387904] (~[59.211344, 59.211344]))  by consistency_graph  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=5, ontology=0]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8944424206004169/281474976710656, 279513256437635/8796093022208] (~[31.776978, 31.776978]))  by consistency_graph  [assumptions=6, ontology=0]
