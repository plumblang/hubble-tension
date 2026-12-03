# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-23544d00cc35d2445f2a4f6ace56f50c5779c3bd4865712bb0bef5336a599295`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `abb8c838752b8c62dc3c803b0814dec0429a65de4048ad1bf1ea32cb6c888f4e`
- Inputs SHA-256: `ae783c4add9ebae139f829f41bb9040a19ec98c1ab1810736b1e1e391ebfb8c2`
- Body SHA-256: `954d505c7448777e8ba2b5b00fc883dec003ef78a276b5d28617a52903a57769`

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
