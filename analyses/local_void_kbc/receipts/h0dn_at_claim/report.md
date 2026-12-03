# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-259d67a1165a39a0e64b4e9824018b81c5a59f89444f287db311c7a91c00c517`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d0b45f16b5f312913fec50493423117a891a022960a9c5439e59b931182fdb61`
- Inputs SHA-256: `ab45416e8af02821eef37d6e6ea1be84a95db3086b5b8352d1a0f3bb21179260`
- Body SHA-256: `f32c1d03cb022b63bad373997d45a1692d90de4dbdf3dcf4cbe18452975fb3b5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=11, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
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
