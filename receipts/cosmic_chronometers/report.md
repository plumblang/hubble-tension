# Plumb Receipt: `ladder/cosmic_chronometers.plumb`

- Attempt: `attempt-a7dd66bf63934ce0b61c3a8c649a58a10263ef018958b5aca27dcc6421b36cae`
- Target: `ladder/cosmic_chronometers.plumb`
- IR SHA-256: `6f008192c7c618024576c82bc6c855e852bcd80d2f144ea9f9222daa2e07634d`
- Inputs SHA-256: `5ef2852b894275126af9ab14bb83a453757ad62ff129b50e817ce0fbfb904df8`
- Body SHA-256: `1222df969d8de190497273639ff32c18a512cfb607a1934908d96836b324f22d`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 2 |
| `compared` | 2 |
| `conflict` | 1 |

## Findings

  - cc15_alternative_covariances     BLOCKED(UnknownDatasetDependence): `cc15_correlated` and `cc15_bounded` both read `cc15_values["value"]`, so the joint comparison would count it twice  [assumptions=3, ontology=0]
  - cc15_box_reference               COMPARED(chi2=[28513500967529997911/4611686018427387904, 208907811973669172423/18446744073709551616] (~[6.18288, 11.324915]))  [assumptions=3, ontology=0]
  - cc15_clock_required              BLOCKED(IncompatibleConditioning): `cc15_correlated` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=3, ontology=0]
  - cc15_high_rate                   CONFLICT(DeclaredBudgetExceeded): chi2 = [62271944176735560869/1152921504606846976, 996351106827768973905/18446744073709551616] lies outside the declared acceptance budget  [assumptions=5, ontology=0]
  - cc15_reference                   COMPARED(chi2=[14276259606357448935/2305843009213693952, 114210076850859591481/18446744073709551616] (~[6.191341, 6.191341]))  [assumptions=3, ontology=0]
