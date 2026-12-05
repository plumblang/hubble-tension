# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-e52f3f07f38c0127d0815cd89f3fc4def5ec9fad4a9fc988f16e29154b0fc758`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `44df71f848e737de2cff4a6ebcdfbbdfd68fea52c050bc77fa4777aa81ff980f`
- Inputs SHA-256: `0f4920f78beab0f7046a2fa549d7ef473bea97bcf85f01ff769ded0006fb9cd3`
- Body SHA-256: `767e968094739495910ab4202b22e29b13f2d7304806430df83ccac76d84d094`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=14, candidate_assumptions=4, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=10, ontology=1]
