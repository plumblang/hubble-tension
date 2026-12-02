# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-69f1839d8031afccc05e6715909816aaa23d400d3fdb46d4ee2f739b2ab57514`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `2e8afb043894bf0df4549be0066f4b4f59a6753f3bf7f28bc90c9025b5dfa664`
- Inputs SHA-256: `45a8cd52576853e4d44488e6b5ae8792489e1e074cb0c9a1702ed062a6d567ce`
- Body SHA-256: `5fac61087d9202fcc8b422cf7d2cb54d9013a728e07a55f8af3a8148f2d124b8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=15, price=21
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=29, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
