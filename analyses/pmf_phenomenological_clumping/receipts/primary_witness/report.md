# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-80048f0e56ca30594bf5231728b31597bc02fa8ea9d6845430ce45392d573603`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `e4d7de5b92b0d076b2d1562daa271dfb922943ab44ddafdcbc6dd7865ede5794`
- Inputs SHA-256: `84dbabee4a145fac0dd2b0ef6bb40126495c33a3db50796933e683942a8d45ca`
- Body SHA-256: `7a47fc55321cef4542ddd0548450e1c4749a578c85d625d8c8197294c08608c3`

## Experiment `primary_witness`

Theory `pmf_phenomenological_clumping`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `40b567bc56a32f11438d24c2c581d551eaac21957e59fe8df569313e6ec4f350`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_phenomenological_clumping  fixed_slice`
- fixed `b = 0.0227`
- fixed `cdm = 0.1216`
- fixed `clumping = 0.61`
- fixed `little_h = 0.7103`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.33418 mag`
- proposed `delay = 0.3 Gyr`
- unused `clumping`
- missing premises `ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=29  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=6  exceeded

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
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=154973852884030503795583371988715939409/42535295865117307932921825928971026432 dimensionless (~3.643418))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=148329165757831458234970386355821606817582729/22300745198530623141535718272648361505980416 dimensionless (~6.65131))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=430900631423800393348641103721133582315/680564733841876926926749214863536422912 dimensionless (~0.633152))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[995198818262876218655/18446744073709551616, 995198818262876218657/18446744073709551616] (~[53.949836, 53.949836]))  by consistency_graph  [assumptions=63, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=7342808950643704985030935737254927813325046357249/26398373324289433960054057290937862042535281557504 dimensionless (~0.278154))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2259406652511447/281474976710656, 4518813305022921/562949953421312] (~[8.027025, 8.027025]))  by consistency_graph  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[5017084535632701/140737488355328, 2508542267816393/70368744177664] (~[35.64853, 35.64853]))  by consistency_graph  [assumptions=10, ontology=1]
