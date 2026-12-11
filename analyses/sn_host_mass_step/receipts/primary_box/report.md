# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-0319032b264903164e9c98d53062f813728aba2f125d887fae77ebb9d873d8f2`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `b9c4a4d78187674a65a1417bf11e67fa4fa05159d174fc76342e30030d975784`
- Inputs SHA-256: `2f130fc25c73f15699f99660155a8dca0e4d6eaf3daff8753c0227e770ba56bd`
- Body SHA-256: `627bb6dd7ad1a760c197f14421c3b0de9426faca35467770ca89ffae95e76fd4`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=9, price=4
- Unsatisfied Conditioning: calibration.pantheon_disjoint

## Open Goals

12 open: broken_premise=1  unproved_assumption=11

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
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
| `blocked` | 1 |
| `compared` | 8 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 21 |
| `open_premises` | 11 |
| `tested_domain` | 22 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067112237335525298757107029637551/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=8, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4513054360142477497442859862012453711296339/696898287454081973172991196020261297061888 dimensionless (~6.475915))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[104066541831387437209/4611686018427387904, 208133083662774874419/9223372036854775808] (~[22.565834, 22.565834]))  [assumptions=50, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=9, ontology=0]
