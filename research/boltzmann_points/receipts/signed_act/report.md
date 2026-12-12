# Plumb Receipt: `analyses/extra_radiation/signed_act.plumb`

- Attempt: `attempt-26090a8d7a7e876840524e5f686e6ef75b74a8727bd6c12bd3de8c2644d46be3`
- Target: `analyses/extra_radiation/signed_act.plumb`
- IR SHA-256: `86e2ba838066ee45757c45e5c985fae5c1dd367bbfac94aa28ed4989b07abccc`
- Inputs SHA-256: `ed12d1ef4f411bee2475304d81d43fbfe03114a1ab65a187ef617e0e0959f214`
- Body SHA-256: `87f573d90210e7ace0ed5ae7b47af69d0456b7467290cb6c5a06077705ec4963`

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

  - std.cosmology.cmb.act_dr6_floor::early COMPARED(chi2=[5527275968632891/35184372088832, 5566282876984339/35184372088832] (~[157.094632, 158.203275]))  by bounded_gaussian  [assumptions=17268, ontology=0]
