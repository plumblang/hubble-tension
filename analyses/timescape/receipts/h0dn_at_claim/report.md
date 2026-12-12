# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-0e08c08bafa0cf8c01ad0ccf5548f53c7ea203af5d1ea64aa91cd9d06cd7290a`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `e0b590ceb6f848c7a74857586424ecf37f19ac06d0a5aae7a40daf2be973ca99`
- Inputs SHA-256: `de756c6076fbaaf1d019da61c20e64495e4407a34093d17f4e21fb361e2f4446`
- Body SHA-256: `bafe2f3387b22b9348fb1ec67032d074d2a1f4001bfe11e95346728878bf3332`

## Experiment `h0dn_at_claim`

Theory `timescape`.
Published fit `lane_timescape`.
Unfixed coordinates `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  fixed_slice`
- fixed `F = 0.675`
- unprobed `M_B, H_bare, delay`
- unused `F, H_bare, M_B, delay`
- missing premises `ontology.cold_dark_matter, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=17, candidate_assumptions=6, price=42
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=42  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=4  met

## Open Goals

6 open: broken_premise=3  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `empirical_floor` | 9 |
| `open_premises` | 3 |
| `tested_domain` | 3 |

Open premises: `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
