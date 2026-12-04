# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-a6308eb558cfd2ee1edffa477defb7bb1cb24cb6dc1b6c14cc8bbe76cffdc8e9`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `52203d6834469f9874ffd792bca17cbc4aac8bf28638578e289baba078d4debc`
- Inputs SHA-256: `eb748816b83293341d23e61e0c8e631f9a89722fc1d3ad1304a2ccf3122d2765`
- Body SHA-256: `3ce513eea4541a0f3ce17245676c0724b21cf73607c870125ded9acec9409b4a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=11, candidate_assumptions=1, price=20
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
