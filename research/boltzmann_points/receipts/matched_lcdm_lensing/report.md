# Plumb Receipt: `baseline/matched_lcdm_lensing.plumb`

- Attempt: `attempt-1fc4d9ec4b7ea11a3ff7c31173683030a02726575420f28cbbbe8c3561f60c37`
- Target: `baseline/matched_lcdm_lensing.plumb`
- IR SHA-256: `ef835fae62ff5b601a6b3db98c2d6aa0b4560f503eef7c2ad34d68b9b9fe2cf2`
- Inputs SHA-256: `7ee4ba40f7bc6d9cea9fbb8da9467f3058d029b4d58c5f9dbcdff6234208e5c6`
- Body SHA-256: `9cb04d6199153a5ae6e7628a8e7e43acd6758c853a16ff92539abe9d288fa3e4`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `matched_lcdm_lensing`.

- `pp[8…2500]` (`camb.lens_potential_pp`, 2493 multipoles) with declared discrepancy 3/100000000000 and maximum print rounding 1/2000000000000 Dimensionless.

`receipt.json` records each multipole's value and both error allowances.

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.planck_pr4_lensing_cmbmarged` | `regime` | — |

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

  - baseline.pr4_lensing::lensing    COMPARED(chi2=[38422771963831727011/4611686018427387904, 159274234946417041115/18446744073709551616] (~[8.331611, 8.634274]))  by bounded_gaussian  [assumptions=2506, ontology=0]
