# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-a4b7a23042aad7d4284f31661184b3d57dd4c23adc3a5222c59dd90de7dc6de0`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `7616e0cba09668d84ccd3acb6133ba0f83148a824123c8cff8147baa4327b639`
- Inputs SHA-256: `5481fe8c7f7f6a5e31a658d665e7b09407fb972ba9c5fd61c6098996630080a4`
- Body SHA-256: `4007513a5b1c3b02c0cad00f7e25e69039e5e4d626fe8745a522790144fcc3c4`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614363372931313859065/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=22, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
