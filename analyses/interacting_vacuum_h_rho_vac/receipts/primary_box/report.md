# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-9ccefbcf523a484d8635e03dc1e5428aa8e86aca2f32e7ca0b9cf5c357cdfc28`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `d901894d82aae4c70b01777964471435e898572b6dc99e1e49e25b8267899e38`
- Inputs SHA-256: `dcd3ccf6bac7cba22e111bd5d5a31af47e06b4a14b0c67ca76b242254bddd8c2`
- Body SHA-256: `7932e2052222ee30f9e30d7f1c93b348ed3b599e8612eea6cface004e4171565`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=11, candidate_assumptions=14, price=210
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 4 |
| `tested_domain` | 24 |

Open premises: `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=380536028166972133339304411350457936459/340282366920938463463374607431768211456 dimensionless (~1.118295))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=9039405080253520978059265768708300838151499/1393796574908163946345982392040522594123776 dimensionless (~6.485455))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[965973707992298211243/18446744073709551616, 482986853996149105625/9223372036854775808] (~[52.36554, 52.36554]))  [assumptions=42, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8429145784712073/281474976710656, 1053643223089027/35184372088832] (~[29.946342, 29.946342]))  [assumptions=11, ontology=2]
