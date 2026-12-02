# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-6d95a0c92081f931d6d786d0517672a382603e8262ae90cdc5fe8b1e93d789c8`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `699aa2b18303ab993e99be9636816e6ad9631feb4a992898b60b047c0e8a9751`
- Inputs SHA-256: `ef9193514109eee61f5e374f89ab3b427cd8d32f9e1228ade0e3e7fe63c8adb1`
- Body SHA-256: `2f8cf01ca3ffc95706288974334d3d523daf19d82822d2e660bf0fbfac6adf5b`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=114425866158697646523714541616279645603/10633823966279326983230456482242756608 dimensionless (~10.760557))  [assumptions=29, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
