# Plumb Receipt: `baseline/matched_lcdm_act.plumb`

- Attempt: `attempt-d969c39f19fbae35a2b4c66c16875d825b45cafc9a6f806ca2bd7259c3dc0677`
- Target: `baseline/matched_lcdm_act.plumb`
- IR SHA-256: `d0858906a325af17b57c41724e462366756ed1845c5fd7cd1a2a6aaa553abd5c`
- Inputs SHA-256: `eef9d73c642a3ec2f063fc391814525a342e3d564be1795e600a0fd2681d2c0e`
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
| `unproved_assumption` | `regime.act_dr6_foreground_model` | `regime` | — |
| `unproved_assumption` | `regime.lensed_primary_cmb_spectra` | `regime` | — |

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
