# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-62200c3b6eb8a86d318f1ea34fe6198acf9205ad7e1d3601ed8687a45001df6b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `c0752fdfa184fa5b9f7aebe074656a90f76d28faeca15a0c0a55304bac183dd1`
- Inputs SHA-256: `990f26737f30becc18a222b93c454c37522b469d7eaaf0f8d1c40ed0e10bdbdc`
- Body SHA-256: `15688b21b7bb33e2dbba7281d416f98831b5174bacd4c98a8e517792d0caad6d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=13, dropped_assumptions=1, candidate_assumptions=13, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=114425866158697646523714541616279645603/10633823966279326983230456482242756608 dimensionless (~10.760557))  [assumptions=27, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
