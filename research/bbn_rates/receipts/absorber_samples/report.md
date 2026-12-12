# Plumb Receipt: `research/bbn_rates/absorber_samples.plumb`

- Attempt: `attempt-c56a4b8fdc9259c154d8f06a6aef4d53761f5d78fe10f3e3a22305d344fbe01f`
- Target: `research/bbn_rates/absorber_samples.plumb`
- IR SHA-256: `82aadd85bc72196f4ad2c3aa117c26c50e0b47ac8f4920c080d79c548077685a`
- Inputs SHA-256: `b4f5b1ad8b821440ff9403631c41002408ab38214d9b5e30960c0561b2f71c65`
- Body SHA-256: `f1a0e0cba34801eca62b9ed8e4132e38fd2ab8b7c75455f2dd7f535fdbe1622f`

## Open Goals

6 open: missing_data=1  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_data` | `seven_reuse` |  | supply the empirical input for `seven_reuse` (unknown_dataset_dependence) |
| `unproved_assumption` | `numerics.pisanti_fit_residual` | `NumericalApproximation` | state a proposition on `numerics.pisanti_fit_residual` (`states ...`) and discharge it with certified_quadrature, ode_residual, ode_enclosure, interval_enclosure, or lean |
| `unproved_assumption` | `regime.absorber_neutral_ratio` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 16 |
| `blocked` | 1 |
| `compared` | 3 |
| `conditional_result` | 10 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 9 |
| `open_premises` | 5 |
| `tested_domain` | 2 |

Open premises: `numerics.pisanti_fit_residual`, `regime.absorber_neutral_ratio`, `regime.conserved_baryon_photon_ratio`, `regime.mossa_2020_rates`, `regime.pisanti_2021_standard_fit`

## Findings

  - cold_all_correlations            CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison on every cell of the parameter box  by interval_enclosure  [assumptions=10, ontology=0]
  - cold_eight_over_fit_error        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=10, ontology=0]
  - cold_omissions                   CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=6, ontology=0]
  - cold_seven_over_fit_error        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=6, ontology=0]
  - j1332_cold                       COMPARED(chi2=[1994749400047429927/18446744073709551616, 249343675005928741/2305843009213693952] (~[0.108136, 0.108136]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - j1332_poulin                     COMPARED(chi2=[6368798678858496079/18446744073709551616, 398049917428656005/1152921504606846976] (~[0.345253, 0.345253]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - poulin_eight_over_fit_error      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=10, ontology=0]
  - poulin_large_correlation         CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison on every cell of the parameter box  by interval_enclosure  [assumptions=10, ontology=0]
  - poulin_omissions                 CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=6, ontology=0]
  - poulin_seven_over_fit_error      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=6, ontology=0]
  - poulin_small_correlation         CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison on every cell of the parameter box  by interval_enclosure  [assumptions=10, ontology=0]
  - seven_cold                       CONFLICT(DeclaredBudgetExceeded): chi2 = [67746507112913117895/4611686018427387904, 270986028451652471581/18446744073709551616] lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=8, ontology=1]
  - seven_poulin                     CONFLICT(DeclaredBudgetExceeded): chi2 = [181715191625677360855/18446744073709551616, 22714398953209670107/2305843009213693952] lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=8, ontology=1]
  - seven_reuse                      BLOCKED(UnknownDatasetDependence): `cooke_2018_log_dh` and `cooke_2018_dh` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  by gaussian_ldlt  [assumptions=7, ontology=1]
  - sightline_order                  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  by exact_enumeration  [assumptions=0, ontology=0]
  - varied_rates_cold                COMPARED(chi2=161976529/51840000 dimensionless (~3.124547))  by consistency_graph  [assumptions=6, ontology=1]
