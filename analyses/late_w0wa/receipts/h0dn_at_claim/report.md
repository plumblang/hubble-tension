# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-557257748cf2314d543ff45c00cd44c1e6cea957e5164d7e3cc9511842fb487c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `281e29b75cf7034b01707b243cc94907117ef3e259a7d7ed3847b1645072d729`
- Inputs SHA-256: `ce9c2e02976744e7c960b70e159e64c107e55a2e9994fca893515816f5e86314`
- Body SHA-256: `e6c38445343536c97072db2bd92844d484310870a41717c187a5e4f545e1ebdf`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=17, price=20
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

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=114425866158697646523714541616279645603/10633823966279326983230456482242756608 dimensionless (~10.760557))  [assumptions=29, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
