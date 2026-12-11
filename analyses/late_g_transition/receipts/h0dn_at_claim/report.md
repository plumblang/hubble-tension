# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-f446022fdf52d3c8c9473b8bc55731594d5c38314ed5311e6f33eef50cacfca8`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `e064a5731f5ae11c86a93ae84f0139df3fc0b4407414161d23f6959f5ccfdd12`
- Inputs SHA-256: `de6b81f5d2b2f39835f4eeffaead37f2f8473a9f68df50bad487246136f01d18`
- Body SHA-256: `974e0c7a2bedef5c605b6d44abe1a48a399eab9cc538d4bd7e63a7f0fd49c879`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=17, candidate_assumptions=4, price=23
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=13, ontology=1]
