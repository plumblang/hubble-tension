# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-f26f01b8cc898d7b7c70ad8d91d6e1190e9b8025f20478fcd7ded1cf02ee915f`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d0b45f16b5f312913fec50493423117a891a022960a9c5439e59b931182fdb61`
- Inputs SHA-256: `97f919b5766f108905b23a866968012495faa06b92179a511d321e75b9707799`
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
