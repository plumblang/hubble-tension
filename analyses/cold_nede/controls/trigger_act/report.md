# Plumb Receipt: `analyses/cold_nede/trigger_act.plumb`

- Attempt: `attempt-66c73dbbcd56e3a0913627087e4ca2713b294d7ffc79b26050c173356c30e076`
- Target: `analyses/cold_nede/trigger_act.plumb`
- IR SHA-256: `60498cb18f848f6d6de1a1fd90700bc9c25756e2965d4bf79a4e42ad4df48b7f`
- Inputs SHA-256: `dd49883511060e9f0e921a8c8d2c5127f0a0c498741628a47f0d89f49ec1459d`
- Body SHA-256: `18e4704bd5183ceb4caea48b7a5c9616e8398eb896671e664650036f123c7dfc`

## Open Goals

12 open: broken_premise=1  unproved_assumption=11

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `without_response / act_dr6_cmb_only` | `calibration.act_dr6_lite_response` | grant `calibration.act_dr6_lite_response` through a reviewed prediction or rule for `act_dr6_cmb_only` |
| `unproved_assumption` | `numerics.trigger_bands` | `NumericalApproximation` | state a proposition on `numerics.trigger_bands` (`states ...`) and discharge it with certified_quadrature, ode_residual, ode_enclosure, interval_enclosure, or lean |
| `unproved_assumption` | `regime.act_dr6_foreground_model` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.lensed_primary_cmb_spectra` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_direct` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_full` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_hmcode` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_internal` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_lensing_checks` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_matching` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_recfast` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.trigger_simple` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 16 |
| `blocked` | 1 |
| `compared` | 4 |
| `conditional_result` | 9 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 4 |
| `open_premises` | 11 |
| `tested_domain` | 6 |

Open premises: `numerics.trigger_bands`, `regime.act_dr6_foreground_model`, `regime.lensed_primary_cmb_spectra`, `regime.trigger_direct`, `regime.trigger_full`, `regime.trigger_hmcode`, `regime.trigger_internal`, `regime.trigger_lensing_checks`, `regime.trigger_matching`, `regime.trigger_recfast`, `regime.trigger_simple`

## Findings

  - cold_full                        CONFLICT(CertifiedEnclosure): chi2 = [6013916472371291/35184372088832, 375869779523673/2199023255552] lies outside the declared acceptance budget  [assumptions=15, ontology=1]
  - cold_recfast                     CONFLICT(CertifiedEnclosure): chi2 = [6074742777949103/35184372088832, 1518685694489161/8796093022208] lies outside the declared acceptance budget  [assumptions=14, ontology=1]
  - direct_floor                     CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=3, ontology=0]
  - direct_margin                    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=3, ontology=0]
  - full_calibrations                CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  [assumptions=9, ontology=1]
  - full_internal_calibrations       CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison on every cell of the parameter box  [assumptions=9, ontology=1]
  - full_lensing_controls            CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  [assumptions=9, ontology=1]
  - internal_floor                   CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=3, ontology=0]
  - lcdm_full                        COMPARED(chi2=[5515380620949573/35184372088832, 344711288809803/2199023255552] (~[156.756545, 156.756545]))  [assumptions=11, ontology=1]
  - lcdm_recfast                     COMPARED(chi2=[5533752651709309/35184372088832, 2766876325858317/17592186044416] (~[157.27871, 157.27871]))  [assumptions=10, ontology=1]
  - positive_variance                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=1, ontology=0]
  - recfast_calibrations             CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  [assumptions=8, ontology=1]
  - recfast_lensing_controls         CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  [assumptions=8, ontology=1]
  - simple_direct                    COMPARED(chi2=[1437735193378775/8796093022208, 5750940773522077/35184372088832] (~[163.451568, 163.451568]))  [assumptions=12, ontology=1]
  - simple_internal                  COMPARED(chi2=[2882056063367143/17592186044416, 5764112126741349/35184372088832] (~[163.82592, 163.82592]))  [assumptions=12, ontology=1]
  - without_response                 BLOCKED(IncompatibleConditioning): `act_dr6_cmb_only` is conditioned on `act_dr6_lensed_spectra` requiring `calibration.act_dr6_lite_response`, which the model does not grant  [assumptions=12, ontology=1]
