# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-0227b181eee7d8a34ee3cb4c4229091d59a488d856bc3a8b58dd926e49d3ec18`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `39a978a70b804e851348e9f490dca49bb4a5432e3caa3857694f868170adfb5d`
- Inputs SHA-256: `0f24deabcb96d9d4749e006637f47553e6cadc0248eb9afd58f57a600c5c6d77`
- Body SHA-256: `0c656c0f6945e8ed47f0f040b745e40d842bc0ef9497342a30e0bd73d8a2d33a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=7, price=10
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
