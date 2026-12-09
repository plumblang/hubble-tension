# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-700e45213048c59d490e4eaddc439c13a84c0cab3c3f0165c10e52f2e57ace97`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7b6033173657010d3a2914a0c610e6400c2c62c235d63ddde9cd2730ceb994d3`
- Inputs SHA-256: `b83cda73b75fa75b131f5da7260fcc79ff61330ebbaeda06d00a5818d1e89e78`
- Body SHA-256: `236868a2c63afeb7d7f7ceef9b9e88437707876445ce6c64e1d2d370789bd117`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=12, price=23
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 12 |

Open premises: `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
