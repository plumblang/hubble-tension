# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-fd89abeca87b9cc84d1a6c1d3179e458a0d49eab69d5e21ebe25c2fdc6606632`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `3ecd1600bb093a0f36311cf5382f173433f3bbed7fbcb626db1b0cd741c5e766`
- Inputs SHA-256: `e4fb85648cd1bbc8f76045e1e9011cd8a9c20fb51da12e4afc802ad593f0791e`
- Body SHA-256: `a4f355345ccb1bd82a78c52813cc54958a0b8e98057a976665ba5a2203255ab2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=86, dropped_assumptions=11, candidate_assumptions=2, price=99
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
