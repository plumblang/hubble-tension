# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-4dbb857e8c62d191f9abbc9a485498e4cdf7bef396e17ad33ff2e629b753f17c`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `d627f7dc6f2036a0e579f91de268de39ecd5c93844a5e2d7a398cdbaa8ab720a`
- Inputs SHA-256: `3bb4506e4571faf8a3beb62bcf5b4a6524595c564badb3f5c7a190975b6ad4e1`
- Body SHA-256: `5d85b9b1bbe8cfb1cdd6b85f7eb26ccc54548ba21361af666ca10c92bbf3caa6`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614316181649672542939/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=22, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=0]
