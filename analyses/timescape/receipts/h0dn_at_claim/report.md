# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-43809ba5febd3bbd1cba87b9ec56817bb718f665d0983e82201a2a5694b3c9bc`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `f38b7230b09cae501e6515d0253c9b6a1f2dea4f37a58bbcb131722fbebb285c`
- Inputs SHA-256: `d2f7cdc939aa1f5afefaab39d34bcd69e74b27c192915af4d1cfe9c554bce8c3`
- Body SHA-256: `813ca6d11c9f466a9034e8982a42fc73f57c1c398710c418baa8e8c0361ed6d3`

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
