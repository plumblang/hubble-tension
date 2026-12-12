# Plumb Receipt: `analyses/cold_nede/trigger_act.plumb`

- Attempt: `attempt-1a5ab821872b11338a7ea864f14f80aa634677670f7df9f1dfb03a6e8364e21c`
- Target: `analyses/cold_nede/trigger_act.plumb`
- IR SHA-256: `bb0f80f4f97752c672825407c9f9ab1308e8c545cde2b2721e5b99d29e9f3fb1`
- Inputs SHA-256: `1314e482a43afd697453e9ed1767d8a76ac56d1697cf8894c3cef9c4968b1f83`
- Body SHA-256: `b6c45f5bfdb82c38478d829b59bd41de1ff5a3125df9b25db812eb6450cc995d`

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

  - cold_full                        CONFLICT(CertifiedEnclosure): chi2 = [6013916472371291/35184372088832, 375869779523673/2199023255552] lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=15, ontology=1]
  - cold_recfast                     CONFLICT(CertifiedEnclosure): chi2 = [6074742777949103/35184372088832, 1518685694489161/8796093022208] lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=14, ontology=1]
  - direct_floor                     CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  by exact_rational  [assumptions=3, ontology=0]
  - direct_margin                    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=3, ontology=0]
  - full_calibrations                CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=9, ontology=1]
  - full_internal_calibrations       CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison on every cell of the parameter box  by interval_enclosure  [assumptions=9, ontology=1]
  - full_lensing_controls            CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=9, ontology=1]
  - internal_floor                   CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  by exact_rational  [assumptions=3, ontology=0]
  - lcdm_full                        COMPARED(chi2=[5515380620949573/35184372088832, 344711288809803/2199023255552] (~[156.756545, 156.756545]))  by gaussian_ldlt  [assumptions=11, ontology=1]
  - lcdm_recfast                     COMPARED(chi2=[5533752651709309/35184372088832, 2766876325858317/17592186044416] (~[157.27871, 157.27871]))  by gaussian_ldlt  [assumptions=10, ontology=1]
  - positive_variance                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  by exact_rational  [assumptions=1, ontology=0]
  - recfast_calibrations             CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=8, ontology=1]
  - recfast_lensing_controls         CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=8, ontology=1]
  - simple_direct                    COMPARED(chi2=[1437735193378775/8796093022208, 5750940773522077/35184372088832] (~[163.451568, 163.451568]))  by gaussian_ldlt  [assumptions=12, ontology=1]
  - simple_internal                  COMPARED(chi2=[2882056063367143/17592186044416, 5764112126741349/35184372088832] (~[163.82592, 163.82592]))  by gaussian_ldlt  [assumptions=12, ontology=1]
  - without_response                 BLOCKED(IncompatibleConditioning): `act_dr6_cmb_only` is conditioned on `act_dr6_lensed_spectra` requiring `calibration.act_dr6_lite_response`, which the model does not grant  by gaussian_ldlt  [assumptions=12, ontology=1]
