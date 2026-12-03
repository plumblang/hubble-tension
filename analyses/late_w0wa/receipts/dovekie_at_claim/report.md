# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b4b4c2d12f6970dc0e1e2c2d87376a82b8bc38338d71d51f3d89293e21b2bf40`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5c5b0e88ce7e3669892b6eb3622f0925719c5c6312d394367bd70524948f58e7`
- Inputs SHA-256: `8199e1fa3863b5bb230ee5970e53a5cf378bc3bd60093c6435d994ec505e9ecb`
- Body SHA-256: `ee67caa14f3f65421fd384f7d63121c02171ce97e1c27f0d8014bf99cc833c73`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=29, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
