# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a008e22d1cf56280e58ab7e7ce84a025a10f043aed6218d8fdd380c7f6bba1a2`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5c5affa6315a52bc600d20aa6a088684d17e180e62fd59543083036fa2e3fff1`
- Inputs SHA-256: `a31b1abe53691848c562387b2e219787856d059e47b313ef52aae1323575d0cc`
- Body SHA-256: `031ae60aa12bc9cbf19ea44d9d717bb0b643627ce4873a537273228fe23bfd63`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=108252544686505225313284657592274999705/10633823966279326983230456482242756608 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=30, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
