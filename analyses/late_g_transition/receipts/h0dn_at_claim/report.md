# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-e5748d2d5331a500b29000fee1b401f316f532dbf531eae7c8a7752278697348`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `aee99292c10d8e43eb6b7366281992d3642346b518fffa838f64df36dd68ba06`
- Inputs SHA-256: `b3f32bd83cff91f109cdce826b9ab5d9890080c1c38f9ac4fdc177674d27a521`
- Body SHA-256: `4121a92ab56b6296ff591cb819bfc30946ef59bc1bf7a1080cc5f170c52e9193`

## Experiment `h0dn_at_claim`

Theory `late_g_transition`.
Unfixed coordinates `M_B`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  fixed_slice`
- fixed `little_h = 0.6736`
- fixed `om = 0.3153`
- fixed `prior_g = 0.88`
- unprobed `M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=17, candidate_assumptions=4, price=23
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=23  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=4  met

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | grant `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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
| `empirical_floor` | 9 |
| `open_premises` | 4 |
| `tested_domain` | 9 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=1]
