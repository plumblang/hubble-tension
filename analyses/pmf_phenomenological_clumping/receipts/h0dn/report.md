# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-f2348a2f66a8251cb79173827ecd2f7433e2b90e375bfb4eac736ed1d213fe84`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `fc5563d087ce5f0eaa0dcb975951a9bfbde4351d35861d8548af0dcc57c9e87c`
- Inputs SHA-256: `65795e91a2ebe74b78aeb9ffac21da6df65e98e2af41e96557ecc51488d6b940`
- Body SHA-256: `bdeb22949a0e9c17f0eb9460acdc48cf50ce326f35a98babd5ef82f55221ce2a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=11, candidate_assumptions=1, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
