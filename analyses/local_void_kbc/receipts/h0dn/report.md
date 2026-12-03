# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-06e7baece7e224dea584ea68f92b2091a37743697ac304ec03ecb6117214d6a4`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `f74760495fb7ffb02e2e0ef0d275d54c31727adebf862cd698aef5be51533484`
- Inputs SHA-256: `a132c76d69395ec171fc6e831bc43438a440e1aa50641d923ce257eee4ecc087`
- Body SHA-256: `2cf1b64ca6d596dd4c2296ae68e165aacb69c22e60f2d7ecf6fa42aff3dc4cc1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=11, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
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
