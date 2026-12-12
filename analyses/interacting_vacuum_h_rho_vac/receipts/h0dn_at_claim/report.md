# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-db502e89225301deb33c6f27fd35ba19af953e92889865c92e73a77cb1d36129`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `5edbd08988b9cd21e2b17c18898b75c146e84bc288980ddaafe0c0c8a270ec0b`
- Inputs SHA-256: `b92d1cdf0b21b54747bc8df985788da8893932b6d59f6df2b518143d4cd5cb17`
- Body SHA-256: `4041a0513ad1e983ef0d800acc61ec6d1d028562c930a5288edd5a304e9b4bf9`

## Experiment `h0dn_at_claim`

Theory `interacting_vacuum_h_rho_vac`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `interacting_vacuum_h_rho_vac  fixed_slice`
- fixed `b = 0.02237`
- fixed `bc = 0.14237`
- fixed `beta = 0.2`
- fixed `little_h = 0.6732`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=6, numeric_literals=193, dropped_assumptions=14, candidate_assumptions=14, price=213
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=213  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=6  exceeded

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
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
| `empirical_floor` | 15 |
| `open_premises` | 4 |
| `tested_domain` | 13 |

Open premises: `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=22, ontology=2]
