# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7b98520dafc56cefab0c8128f96f22f8ac0d7355cd7aa2c596c44808a36e69b6`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `9540275f0308732bf882a44c4a4ca063535aca287a8481b493c09e9c99e68745`
- Inputs SHA-256: `f86009ee02c88b57c9d341606b53350b20fbc25ee839ed0263310fe961c0fd18`
- Body SHA-256: `b1bc914495e711ee59385e4c748fa95dab3f7d108bcedfb3d5d7461be822905d`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614363372931313859065/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=7, ontology=0]
