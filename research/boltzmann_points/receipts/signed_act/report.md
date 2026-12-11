# Plumb Receipt: `analyses/extra_radiation/signed_act.plumb`

- Attempt: `attempt-03d410ee6e015e601be10620ca43e8f94e63dc2782b34593136279bb4cb14755`
- Target: `analyses/extra_radiation/signed_act.plumb`
- IR SHA-256: `e0170b4806b47956f884ce17a81f46513a8b6e198724828d23fb41fb6e6136ac`
- Inputs SHA-256: `6f5569f8e2256ac7f779c5d8a84bd09c95826eadb381f0d1331f335f2ec26599`
- Body SHA-256: `d7d884edde5af74eddaa656eccda560f27710b89a735e55b0b8e17062f0e3107`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `signed_act`.

- `ee[576…6325]` (`camb.lensed_ee`, 5750 multipoles) with declared discrepancy 1/50000000000000000 and maximum print rounding 1/200000000000000000 Dimensionless.
- `te[576…6325]` (`camb.lensed_te`, 5750 multipoles) with declared discrepancy 3/100000000000000000 and maximum print rounding 1/20000000000000000 Dimensionless.
- `tt[576…6325]` (`camb.lensed_tt`, 5750 multipoles) with declared discrepancy 3/5000000000000000 and maximum print rounding 1/2000000000000000 Dimensionless.

`receipt.json` records each multipole's value and both error allowances.

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.act_dr6_foreground_model` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.lensed_primary_cmb_spectra` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 17262 |

Open premises: `regime.act_dr6_foreground_model`, `regime.lensed_primary_cmb_spectra`

## Findings

  - std.cosmology.cmb.act_dr6_floor::early COMPARED(chi2=[5527275968632891/35184372088832, 5566282876984339/35184372088832] (~[157.094632, 158.203275]))  [assumptions=17268, ontology=0]
