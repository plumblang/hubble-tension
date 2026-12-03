# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-4b38a57bbbf0a060e590a0581a78ae3495b49f852268a6f79636f1e830661600`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `ecbfc6abb104977f268f4028f772128f5487423105654e4d971f84faef2e886f`
- Inputs SHA-256: `370742b4fbbf425c4135b8b12b0b7e21d3145824e8658e612ef7498b03af7b15`
- Body SHA-256: `3ebfd79ddc955ac5c02a564d27f3f94e9de685b776b83ad8a3b45c83a766a837`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=11, candidate_assumptions=1, price=37
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
