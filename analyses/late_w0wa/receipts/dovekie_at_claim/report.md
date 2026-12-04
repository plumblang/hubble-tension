# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-2d7e3c718b6f483d3b6026e2ae6722f06cd8123294aa13a0f363c76e12e18294`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `e7646622edbd39c15426f5d36b1d1dba905570c3a3486a14377f6b2b9a3823a6`
- Inputs SHA-256: `32572c2dba5e28ddd547ba3bc55d729a280d4391bbac15caabb2d8c8537fe838`
- Body SHA-256: `31833f872486d0a84c21a6f55c9bb37a38c91b84a565dbde69839f6d02dcb50f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=15, price=21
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
