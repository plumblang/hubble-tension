# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-ea460efb1abd26da09c2c5cb760eb1b3c2c9838a16c092a0cc51753ca1d6940a`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5c5affa6315a52bc600d20aa6a088684d17e180e62fd59543083036fa2e3fff1`
- Inputs SHA-256: `a31b1abe53691848c562387b2e219787856d059e47b313ef52aae1323575d0cc`
- Body SHA-256: `f1ec57aad2317d72341318189e58aa4b350441dfae1937306f047ab83719b6e4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=24, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=30, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
