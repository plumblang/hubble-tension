# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-09654b03d93d4c327c4dec1864b5aa5224c5fcdaa4e6eedd87a3b69559426b4e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `45f48d3d130141f447eb30a0102e6f25a4b3e7d00914882734bd739bc2b9b328`
- Inputs SHA-256: `b35c8e4acad3461a7318bb07649e6d59e2b56c0cd4bd28456680ff20276102bb`
- Body SHA-256: `ce9f0d399c7b2c16ef97e0b043685d1233f48c1f4a899720238e27f0d76fcf85`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=10, candidate_assumptions=5, price=26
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
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
