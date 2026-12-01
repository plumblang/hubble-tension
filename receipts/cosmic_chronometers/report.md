# Plumb Receipt: `ladder/cosmic_chronometers.plumb`

- Attempt: `attempt-c27c08b914fb8c0f185ccb340b6376fadf72b5d88c001a5e1cd40883c173506a`
- Target: `ladder/cosmic_chronometers.plumb`
- IR SHA-256: `d655a923ae6f058e986278864d5e000ff7d449b7e4db20499810e63e7fd88609`
- Inputs SHA-256: `780a2562c2ea45b21597fdc76156922d457b0133da2ffbcac01ec70806bef6b5`
- Body SHA-256: `2498f9500e37b44ab2d5bcbd6dccfd430ae87f96641b58fe4e9f4abe4a313199`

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
  - cc15_high_rate                   CONFLICT(DeclaredBudgetExceeded): chi2 = [62271944176735560869/1152921504606846976, 996351106827768973905/18446744073709551616] lies outside the declared acceptance budget  [assumptions=5, ontology=0]
  - cc15_reference                   COMPARED(chi2=[14276259606357448935/2305843009213693952, 114210076850859591481/18446744073709551616] (~[6.191341, 6.191341]))  [assumptions=3, ontology=0]
