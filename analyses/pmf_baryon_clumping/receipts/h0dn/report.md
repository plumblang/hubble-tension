# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-58416edf707d34ee796a071a5213e5e0af180752d24f83b9591d8fa98b964996`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `f83ceac82d61c87d09099120a40c4df015d3b368d8794bb7559609d28d1a0f36`
- Inputs SHA-256: `707edd01c34995fc867813d2131c3e497da71f39feef16d983e2e6aef642fdb3`
- Body SHA-256: `e3d16f627dc7031115405039be2c67eeedfa529d9e903ef85871d109f52a3431`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=5, price=42
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
