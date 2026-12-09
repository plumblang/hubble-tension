# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-2c02eef1333b5d86cf57f8683111db56487126b4dea451f752adff05502a340c`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `a5db4264a782cb8470f2c80ddf9eac3228f96c3160f1e4ba39a368121f2744fd`
- Inputs SHA-256: `629ee60a45fbdb30a0d93d4e19df24490f1293dd6c78165b498f22b8ceb6727b`
- Body SHA-256: `489d3f00d81b6b09a7623a4b347805aca2f82f9838ecbf519130acb061a2d7c5`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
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
| `empirical_floor` | 18 |
| `open_premises` | 5 |
| `tested_domain` | 19 |

Open premises: `numeric.gl8_quadrature`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=91383004856811377005071749952084187657/42535295865117307932921825928971026432 dimensionless (~2.148404))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8960551227594294897436633753077720368686417/1393796574908163946345982392040522594123776 dimensionless (~6.42888))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1002479273001845553325/18446744073709551616, 1002479273001845553327/18446744073709551616] (~[54.34451, 54.34451]))  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8360828390216541/281474976710656, 2090207097554171/70368744177664] (~[29.703629, 29.703629]))  [assumptions=8, ontology=1]
