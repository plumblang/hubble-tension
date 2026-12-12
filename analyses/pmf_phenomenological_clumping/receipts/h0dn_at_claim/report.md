# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-85c1306f2dca2962adeb5700569e35920f620e96c327f834997c6fae79efd45d`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `1a6f16a0bbaaba8b63d7a92fd8b189601aca9a8444e86a7102deca1ffa4d8130`
- Inputs SHA-256: `918083261d695484c8b596c21f632055688b62e0caa455029a83daa048b4ff87`
- Body SHA-256: `96591f1e42ea6f8d3cb6405996351b120c2b0c85bf785a19863f213fbf85764e`

## Experiment `h0dn_at_claim`

Theory `pmf_phenomenological_clumping`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_phenomenological_clumping  fixed_slice`
- fixed `b = 0.0227`
- fixed `cdm = 0.1216`
- fixed `clumping = 0.61`
- fixed `little_h = 0.7103`
- unprobed `M_B, delay`
- unused `M_B, b, cdm, clumping, delay, little_h`
- missing premises `ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=6, numeric_literals=11, dropped_assumptions=17, candidate_assumptions=11, price=34
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=34  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=6  exceeded

## Open Goals

6 open: broken_premise=3  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | grant `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.early_cmb_compression` | `regime` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
| `open_premises` | 3 |
| `tested_domain` | 12 |

Open premises: `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=1]
