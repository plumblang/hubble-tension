# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-3db6d147360267f1069f071349b2980ff722bbf6db5cc3bbcd345431768df383`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `9cdb77450be1b9bb9c756730f81471d1092d1e6d150d2deafd3d3b3b61fa27e5`
- Inputs SHA-256: `b29813f674f535ff79215ff843611747c17ce8299648207c37fccfe6aca183bb`
- Body SHA-256: `3f1a6de33cdbc17c97c8bf74803dda50dd904538da49e42eb6cd81e59ca623cb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=11, candidate_assumptions=1, price=37
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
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
