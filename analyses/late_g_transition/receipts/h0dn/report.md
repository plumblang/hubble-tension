# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-7e2390ff6cdebddd949d40ec6330fae735faace4b79ddecc87f1eb2582edc029`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `4cfd2970ab09718676b3ac9f7dd48c8ef084e5b7456cb585efac595a98f3b078`
- Inputs SHA-256: `1012bbeea90b7b7a3b04e2c0442a5db7e24f4f83324b18e0778d4aba2f505c45`
- Body SHA-256: `09f0de6b6aa870aa0690f84b187aa68977c9f537c2dc82704c7346890b7c5984`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=2, price=17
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
