# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-83aa1e4dbd5f18d0f023367f1f77ff20189303b31a2ed2f7a155deb27b158ad0`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `aa289f181f9256440ef2f4be25eb24b4a4af0c76b61acaa27a17926be821d2dd`
- Inputs SHA-256: `7a5079436d39116bee71433e672a270306b60c7e79a062eb98ba6e6c68b95115`
- Body SHA-256: `327f7d850bd943a3a139d5254466f17a5b498f37be19330b631d13cf1dc39a23`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
