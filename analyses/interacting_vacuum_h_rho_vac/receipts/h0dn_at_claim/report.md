# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-c4f25e61e9baf5e9083732cba8596767b0ee8deba97bf84a82357e4010e912d9`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `a0490e72abf2bfe178b1f2a5fb5904f6a62e3b6347abc8dcc5148277e850984d`
- Inputs SHA-256: `009a3a766914ffaaa2eb4a40a40b61f81b462ab8be140a6309a66b3d3d2715da`
- Body SHA-256: `fc3382bfe75acc3879bd1ad904677dd13a6c5ebb244ac94326d20bc3d077401c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=197, dropped_assumptions=10, candidate_assumptions=11, price=209
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=18, ontology=2]
