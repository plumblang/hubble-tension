# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-ff103d0801127f2f606e521cf26a526f7b90842d4acc4c64da1a46c1a8888d9c`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `cb957f39a6a5953fab2547bef029039d2052da2431680854508a0956cf5a58ef`
- Inputs SHA-256: `230a525a5ca8a6e839087d5fa5ff50b490291fa02826f60b1e065a4072129002`
- Body SHA-256: `80fc25de11578051d63a5bbf37f941477699aaafc3346c8578f375b9f7d5b23e`

## Experiment `h0dn`

Theory `cold_nede`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_nede`, `little_h`, `log_mass`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cold_nede  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, f_nede, log_mass`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=15, dropped_assumptions=11, candidate_assumptions=13, price=29
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=29  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=3  met

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.nede_acoustics` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_late` | `RegimeApproximation` | — |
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
| `empirical_floor` | 12 |
| `open_premises` | 5 |
| `tested_domain` | 12 |

Open premises: `regime.cand.nede_acoustics`, `regime.cand.nede_late`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=1]
