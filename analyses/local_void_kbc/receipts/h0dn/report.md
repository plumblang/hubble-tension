# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-af28083b830399193cccfa2352812db0fdecc037959394c82e0d64bfc28250fc`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `1f200c397aab68962676990a485a5acc0adcd754069d33fbe53e724e7ca7d2f2`
- Inputs SHA-256: `c6863cfe08e1fd78e50b69a8bc225e8bdba6e3d8ee8a27effa4ba1119e47dcb4`
- Body SHA-256: `51df8116017b4447d787daa7fbf731a8c8f914915e246c9c7fba3ea6f348ae95`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
