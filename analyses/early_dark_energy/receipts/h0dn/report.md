# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-8ef933fb6d06e3905d8e3668260947c43510072cf29046b0274772d5ee85cb08`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `06e25b1750e53bdd13a51f04d82877f6c0df6e0cfd60d075f2f6552f8556f214`
- Inputs SHA-256: `3c8be02139acae8784c824dc5f5e09bf4071413d63fa6907baa6a62345833912`
- Body SHA-256: `e36e22d58963f0b3cfb9ebbb4c1c5ac86a50310291c67bb53b165f544195ecda`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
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
