# Plumb Receipt: `baseline/matched_lcdm_act.plumb`

- Attempt: `attempt-0592dad4cf1ba7bf60cecd24a47e6cf28caafc9f0d5015c0047df12cdc212d27`
- Target: `baseline/matched_lcdm_act.plumb`
- IR SHA-256: `d0858906a325af17b57c41724e462366756ed1845c5fd7cd1a2a6aaa553abd5c`
- Inputs SHA-256: `f4c6752c1e6d48482bd376daab09a9be60b012f138353bfaf6234e75a3540016`
- Body SHA-256: `dc0f9103779e179b62a160534080b1977090ded019dd5bec4160c353942e77bb`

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

  - std.cosmology.cmb.act_dr6_floor::early COMPARED(chi2=[1389257144744333/8796093022208, 43721766410535/274877906944] (~[157.940252, 159.05886]))  by bounded_gaussian  [assumptions=17268, ontology=0]
