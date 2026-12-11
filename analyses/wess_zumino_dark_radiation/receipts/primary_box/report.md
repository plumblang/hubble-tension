# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-2197b4af6610a29459ae0cfc5ef2981db46e93370ceea84049b8465ce395bd46`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `b3eb0c9446abea7efa818cd465bc940b78d3d287dbd2930eda4566dbb2f0d94e`
- Inputs SHA-256: `09838fc25f1a9fcacfe52f6fcd245107cf1c39db33357e0f2ea5635cbeb1c00c`
- Body SHA-256: `0d3d736d713f0996aa71a653552a662fb910b7991f10227ed1645260d9025023`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_acoustic` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_late` | `RegimeApproximation` | — |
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
| `postulates` | 4 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 26 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.wz_acoustic`, `regime.cand.wz_late`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=56675415707251283267014460187138293543/21267647932558653966460912964485513216 dimensionless (~2.664865))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=35770817251149520396998061973784350633089241/5575186299632655785383929568162090376495104 dimensionless (~6.416076))  [assumptions=9, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1002086824660254339147/18446744073709551616, 501043412330127169575/9223372036854775808] (~[54.323236, 54.323236]))  [assumptions=40, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2073266891954449/70368744177664, 8293067567817937/281474976710656] (~[29.462895, 29.462895]))  [assumptions=9, ontology=2]
