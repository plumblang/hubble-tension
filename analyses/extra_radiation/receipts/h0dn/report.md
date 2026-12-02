# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-affd3346e86a2154e8ae794822a61dab0c369c51cbd4b927266b4653dd8fe3e9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `3b3c80c2f7f94ddf281efa78251fbbb979789ab86b6a2ba94f4e7a1635176cd2`
- Inputs SHA-256: `1039fb841cd95a3ca3fe0c67a0de2ce36c0f6ed262b937471a45860468690ab4`
- Body SHA-256: `cfce9a7c44849788db9fcc4b1f41cb8d296f94fe0a21f282f11a375d487ea1c9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=5, price=20
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
