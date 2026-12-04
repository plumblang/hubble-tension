# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-06b87a736f9d8bdd7da0b4d216796f059a8a2f03fc150e1b2db0df1376dcda27`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `8eb6cdbb1285a8ba1a2662736966f1a2c3416e9021dca8574c92980412dbedef`
- Inputs SHA-256: `06717ac976173586ee74e8ef6bbe57258f74f0495e0674b0cd44f50406ea5486`
- Body SHA-256: `01a2b07844792d5a97dc8084b4247b6f472c8df58c2d2de491424810177e3e6f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
