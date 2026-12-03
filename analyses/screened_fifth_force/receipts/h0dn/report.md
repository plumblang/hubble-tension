# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-ff326ada8b81f269548a82d80d794f349119a99f0db0712f5645e70c3e98cb79`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `30eecb85f5d8650c754c7ec7aaf2b154614903aff47215a59468836bcc9ff44f`
- Inputs SHA-256: `e9e31fc3021471a60b1b6607e0186f48f387dbce2c0843905b2672689c00eddd`
- Body SHA-256: `b1e8499cb143c55066a8097917363261919c3f628edb88fb8490ea5ed5cda2d9`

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
