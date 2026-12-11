# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-75874cca88d3fcdb72a3cbdbe9c46a88d56ec898f6cc04c9f0d68adf9fa2b0e1`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `94103ed213a96956cbe435ec3edbd06e8ceb97875a783334ea7d60ead674409a`
- Inputs SHA-256: `1ada52f0be572a23af04d6dd4dcfe7b2529076044bc2b330488f68d4a3cbd630`
- Body SHA-256: `ca2194e8629328152939a357956cfc86be40d69179fd8403bd477ee7a06aadcd`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=154973852884030503795583371988715939409/42535295865117307932921825928971026432 dimensionless (~3.643418))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=148329165757831458234970386355821606817582729/22300745198530623141535718272648361505980416 dimensionless (~6.65131))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=430900631423800393348641103721133582315/680564733841876926926749214863536422912 dimensionless (~0.633152))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[995198818262876218655/18446744073709551616, 995198818262876218657/18446744073709551616] (~[53.949836, 53.949836]))  [assumptions=63, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=7342808950643704985030935737254927813325046357249/26398373324289433960054057290937862042535281557504 dimensionless (~0.278154))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2259406652511447/281474976710656, 4518813305022921/562949953421312] (~[8.027025, 8.027025]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[5017084535632701/140737488355328, 2508542267816393/70368744177664] (~[35.64853, 35.64853]))  [assumptions=10, ontology=1]
