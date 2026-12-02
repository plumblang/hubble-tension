# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-8f46e0c2ede0d6e7c8a0b2adb7a9b1848367c1da9515fb6a318fec0be97d1ef8`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `e26939131b6aa3d0b2503c7cd2f82e73965e9cd4f06da94d86d1f268d6459110`
- Inputs SHA-256: `58b869188eb0ee94e3e80626703dd2e3b1baf9c9d4e62097cf81b1b1ecb846f9`
- Body SHA-256: `d402c6f76ab67b138c13b733a22d57450af285dd216f00e2050d1c8913ff06b6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=6, price=27
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
