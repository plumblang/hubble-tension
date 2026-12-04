# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-7c5900ae710c814ffbcb14011dab6fb6b25832c95a3110b762d1c541c6936503`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `b769f43ec8c10ccc33db80bac9c70cb0d15f34ed9606b93ad768af9dc2c38cf6`
- Inputs SHA-256: `58c474c4bbe29ba463db933fbfa9254a889e34e911a76d078d4bd24c3ec99a10`
- Body SHA-256: `33987afbfa79b4f0178da52075bfc25fb491b9f9ec2da252ba446b682ac4539e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614312865080722033449/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=23, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
