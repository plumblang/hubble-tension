# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-dea011f0826795713c6f23bf90ac5fe1658c3d406a696ccb2b9e6b7261a76ff3`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `4b2d7d31d6ac8cabf425e5fb8e68a21ee7f50445fb1250801f6673b09ca1704a`
- Inputs SHA-256: `f87465db8f2077a9f2edcb8f446a5a60f3c777d3562d1fad1af57621fc5bccc7`
- Body SHA-256: `920beed7227c918d19b67e86730152f123f7d63eb850dd1b5e80210203096d63`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=10, candidate_assumptions=5, price=26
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
