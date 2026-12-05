# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-28c412c9c305a988572f5a0c0d9f99ca38b10df3b94cc0642b142bb4cb1d19db`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `033e53a01b153c8b3955434d94af6133363a1b28339c320f4e19d48a06bddf5e`
- Inputs SHA-256: `fc74af70d4c769a376d09314c478b318c05d1150764993a2c5926d3009ae05ae`
- Body SHA-256: `6c91cb85796cfbfb01e01fb210c54348238aaddce3d04bd7d6c0a979036d892b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=3, candidate_assumptions=5, price=8
- Unsatisfied Conditioning: stat.h0dn_gls
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614316181649672542939/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=25, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=0]
