# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7aca2c0b16d58dbcd86a2594491cf13005882409f0287706a70c393ce1a598f9`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `d627f7dc6f2036a0e579f91de268de39ecd5c93844a5e2d7a398cdbaa8ab720a`
- Inputs SHA-256: `3bb4506e4571faf8a3beb62bcf5b4a6524595c564badb3f5c7a190975b6ad4e1`
- Body SHA-256: `e70a6f6d12c3c72f1265b0a5875c03ff5ce16bec8fa20179333905c74b5891b1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=3, candidate_assumptions=5, price=8
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614312865080722033449/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=22, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=0]
