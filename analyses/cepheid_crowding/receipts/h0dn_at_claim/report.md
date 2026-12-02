# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-ba2a25a75fd7eed9a66e88e3b4a94c35dc6aa47f0f525fe779730b702811cb11`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `3eeee37aca8721ed68d8788d7ba408d3fb4687b361e3514617a711edac1d6c73`
- Inputs SHA-256: `7fdfc33dbd7e663501dd9b2288f020f79f2b4ae7f5430662ba4e748b4a631822`
- Body SHA-256: `8f0a05456f8fa9b2150a71d308a156b91b478703cb738cbde68ab18d10001090`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614363372931313859065/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=7, ontology=0]
