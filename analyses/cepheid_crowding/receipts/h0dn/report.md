# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6587ab412fadf66b27e8fd603beed1eecad86d76b283dabdbae5423da75bc434`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `e19e1ff864b015aa9ee240d5cd102a6a7f46a1da2e94d7c81fada6bdd0ac9da5`
- Inputs SHA-256: `5b52319041be00edfa553944de3c3dd2ba94d10803d4ee4f99e3b859b36d1c63`
- Body SHA-256: `138c73027ad24394bc7a070a30e3713bf2ff3cd4d0c6a6d48f93744518dc526b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=5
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
