# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e618350874b977653b4ab8494de6c68d23dc7a4e05520d594e7e9c707fd58f72`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `13a19279f971f21302b747e034333af160e8979d1223d9fcd3feabac93efce70`
- Inputs SHA-256: `b4ac0f2b2b20417c4e7fcabb844b7b123dba2a1754ea01fbb3823929a2703feb`
- Body SHA-256: `696600ab454f3be255090d42b32593647fc9938267c0ef35324f8d2470170b54`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=18, price=20
- Also: `vacuous`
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
