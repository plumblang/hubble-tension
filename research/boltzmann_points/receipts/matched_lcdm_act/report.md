# Plumb Receipt: `baseline/matched_lcdm_act.plumb`

- Attempt: `attempt-c14e848a16bce6545d0949969cf05f0103b6f1fd681f2380bffd6377ebafe7c2`
- Target: `baseline/matched_lcdm_act.plumb`
- IR SHA-256: `cb91b9b4b63927e45d863be0e90727e08c240135cab437d626ef9b18414115c0`
- Inputs SHA-256: `71d3dc06ed818f3f704154a1ed1dc826911ebb269b4d42ee973142cd54f3864e`
- Body SHA-256: `e5b9bd4f13463558b70776270c73b735327b7a1e3f017c741d6956c9e552d1b7`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `matched_lcdm_act`.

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

  - std.cosmology.cmb.act_dr6_floor::early COMPARED(chi2=[1389257144744333/8796093022208, 43721766410535/274877906944] (~[157.940252, 159.05886]))  [assumptions=17268, ontology=0]
