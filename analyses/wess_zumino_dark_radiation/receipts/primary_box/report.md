# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-bf1b627bc89b78527aab42a4a3cdf805da42a1cb48002fe363d488f170deca8b`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `a3b09d747e966dda2393ecf801a3166b63a88712edc7233b786bfb87a220ce07`
- Inputs SHA-256: `78ee799f97399d94e8d9b916f4558f2eccb6734966a95fd78b44d1d549c7b7bf`
- Body SHA-256: `b4b3347ecbf3e3cc54d69cc96684f01e2ee1e07e205d0624444064ae90ccc491`

## Experiment `primary_box`

Theory `wess_zumino_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.16]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `n_ir, log_zt`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=36  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=56675415707251283267014460187138293543/21267647932558653966460912964485513216 dimensionless (~2.664865))  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=35770817251149520396998061973784350633089241/5575186299632655785383929568162090376495104 dimensionless (~6.416076))  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1002086824660254339147/18446744073709551616, 501043412330127169575/9223372036854775808] (~[54.323236, 54.323236]))  by consistency_graph  [assumptions=40, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2073266891954449/70368744177664, 8293067567817937/281474976710656] (~[29.462895, 29.462895]))  by consistency_graph  [assumptions=9, ontology=2]
