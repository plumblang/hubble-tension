# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-0151abb2453e5ca82ef6827899e1d1fbe8b6662dfb7b36e10f0b48e9e3f1bf74`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `032061194faab34644f10783e3e9e46dbe463b9e3efedc47704f50178171a1b6`
- Inputs SHA-256: `b9d63be294ae561544d2688d493746f2662ef63d74ce53d85d3615c41ac9a48e`
- Body SHA-256: `b66eb91fa668e36d93d28471c811381517b11de1785ac73c1cc284cc2732f962`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=14, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=29, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
