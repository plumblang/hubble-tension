# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b7c73e57c3a6c57767b24c45799893bfc807dc85249ccb3119e4a1e337bd754e`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `a0dfba558e59cda3f753d37e74457adfc77acf5f37eb465f2bd71784f9947522`
- Inputs SHA-256: `2a6e1587db015d1d55aedeb019b982ebfac29150525ec2ce4a9a548489810865`
- Body SHA-256: `09daa77b3792a5abadc703dc534b10e923ea830d3834e2ceaa0ee6e63b617345`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=18, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=114425866158697646523714541616279645603/10633823966279326983230456482242756608 dimensionless (~10.760557))  [assumptions=29, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=16, ontology=2]
