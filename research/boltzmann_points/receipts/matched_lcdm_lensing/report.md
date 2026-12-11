# Plumb Receipt: `baseline/matched_lcdm_lensing.plumb`

- Attempt: `attempt-b846d8abf9f87cadd755e92990e7dadd93bddf198cdf9022db671216641bd7da`
- Target: `baseline/matched_lcdm_lensing.plumb`
- IR SHA-256: `58e64d51c7e024b82207457b16c0bccb726e0477eb86fa6db7ad6e45e93124e8`
- Inputs SHA-256: `a7e3af1994817cb2622e40734e16bf6f36d9af5f76d02683585f4e51bdb195e0`
- Body SHA-256: `e7ea36d17b99134e12404910a327024082d6087471ebdd2a0881635cd060b3d4`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `matched_lcdm_lensing`.

- `pp[8…2500]` (`camb.lens_potential_pp`, 2493 multipoles) with declared discrepancy 3/100000000000 and maximum print rounding 1/2000000000000 Dimensionless.

`receipt.json` records each multipole's value and both error allowances.

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.planck_pr4_lensing_cmbmarged` | `RegimeApproximation` | — |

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
| `empirical_floor` | 2 |
| `open_premises` | 1 |
| `tested_domain` | 2503 |

Open premises: `regime.planck_pr4_lensing_cmbmarged`

## Findings

  - baseline.pr4_lensing::lensing    COMPARED(chi2=[38422771963831727011/4611686018427387904, 159274234946417041115/18446744073709551616] (~[8.331611, 8.634274]))  [assumptions=2506, ontology=0]
