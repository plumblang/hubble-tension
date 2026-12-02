# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-2b9edb349c0cb29738428e556f08c616f534ea4a60910bfc0305ef362b9a7661`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7f09cbef9315139240404d6ecfbe935e3f735e9db9c2494e7e3cd6b81795501f`
- Inputs SHA-256: `a951bfb1dc8e4744a1cbd48e8a08dc29a4a476d854468da587c85fadc26500e0`
- Body SHA-256: `42ef340382b36f036d8659e6500c4bc1a04f757d83e77113944fe75270459931`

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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
