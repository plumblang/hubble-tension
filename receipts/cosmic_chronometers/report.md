# Plumb Receipt: `ladder/cosmic_chronometers.plumb`

- Attempt: `attempt-d655a923ae6f`
- Target: `ladder/cosmic_chronometers.plumb`
- IR SHA-256: `d655a923ae6f058e986278864d5e000ff7d449b7e4db20499810e63e7fd88609`
- Inputs SHA-256: `91f5302ec6a2472bb8c19e217371e36d718ce1b3bcb24b1ac3a96d9b6a56a629`
- Body SHA-256: `515650c66744c027f8003bf07839589a1ad15cec1df8b432c9221f07a42727a7`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 2 |
| `compared` | 2 |
| `conflict` | 1 |

## Findings

  - cc15_alternative_covariances     BLOCKED(UnknownDatasetDependence): `cc15_correlated` and `cc15_bounded` both read `cc15_values["value"]`, so the joint comparison would count it twice  [assumptions=3, ontology=0]
  - cc15_box_reference               COMPARED(chi2=[56925767949069781919/9223372036854775808, 208907811973669172423/18446744073709551616] (~[6.171904, 11.324915]))  [assumptions=3, ontology=0]
  - cc15_clock_required              BLOCKED(IncompatibleConditioning): `cc15_correlated` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=3, ontology=0]
  - cc15_high_rate                   CONFLICT(DeclaredBudgetExceeded): chi2 = [62271944176735560869/1152921504606846976, 996351106827768973905/18446744073709551616] lies outside the declared acceptance budget  [assumptions=3, ontology=0]
  - cc15_reference                   COMPARED(chi2=[14276259606357448935/2305843009213693952, 114210076850859591481/18446744073709551616] (~[6.191341, 6.191341]))  [assumptions=3, ontology=0]
