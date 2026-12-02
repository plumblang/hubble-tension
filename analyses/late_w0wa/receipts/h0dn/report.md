# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9c8b942670b915dae6abc3034b668165bec2a60c97d51b6e31b33906a08339bd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `f261ae8cbd59b85852ab85e0f9e51ceb18ba6f09f5cdaa5a5a7b13a0d53dfd20`
- Inputs SHA-256: `54ff5685355b0a34bdd7f3041e5d154e6083b0932e71c42a66d9a4fa7c8566ee`
- Body SHA-256: `0f9205abecc275937d61b6c5302882f7991d9ac0aa57fc48d14df27a9e4addc3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=9, price=27
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=16, ontology=2]
