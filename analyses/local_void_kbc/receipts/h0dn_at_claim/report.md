# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-9a9ad742fa3c5d08063b649dece6fde8a0f27ba2c6f68e60826b2b60069dc0a9`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `32431bff346d613ae634e6945ae74e4db9f382bedf658586dcb399d1f4b7d899`
- Inputs SHA-256: `dc0a0432f3d001babaeb4715619d9d8a7197f6f4618359c57df3b4b4e863c21b`
- Body SHA-256: `eb06184be6b0f376713cb55d4ce099e5011875897d47a2d46d35a4b6d6866a52`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=14, candidate_assumptions=1, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=12, ontology=1]
