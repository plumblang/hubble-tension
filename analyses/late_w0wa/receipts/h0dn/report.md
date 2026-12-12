# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-c7d9fc1f25a4d965663d19ea80694ff59595cba2d35bbb37df6f1b91bccfb57b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `9386de97e97c3d4165efa5c538248d0b7f913167267b7f1dc74687f43ab0e104`
- Inputs SHA-256: `28bdcc7bf7e5a9f6c38cdf58a735cb143cf0dbbde12e1e6836b6beb1bff06910`
- Body SHA-256: `86819bf538b39964f364f4b1db9df0a4ae804c8d159f8d42de08c4318fa01be1`

## Experiment `h0dn`

Theory `late_w0wa_prior`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_prior  declared_domain`
- unprobed `little_h, b, M_B, delay, w0, wa_fraction, cdm`
- unused `delay`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=10, dropped_assumptions=16, candidate_assumptions=12, price=33
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=33  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=7  exceeded

## Open Goals

6 open: broken_premise=3  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | grant `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 14 |
| `open_premises` | 3 |
| `tested_domain` | 12 |

Open premises: `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=17, ontology=2]
