# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-d3bad89bca9d75d3b6d66d82c91ba30e72ffa500a4bcc79af395e1586407fcce`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `40b4c8ea246e6225a3879e331d937af01463972649f5144861d22557a3053943`
- Inputs SHA-256: `8c0ebf67450be92de5cf49ee35c9abc12bce3de110b1198cdf4d2c44ac10a20d`
- Body SHA-256: `dbfb9f5af8b17eef110f4e2490c29b6a0a9dda7ad8661f0959ce8ad997564679`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=212458707740269146551371903940302981959/21267647932558653966460912964485513216 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3035191426462005/140737488355328, 6070382852925649/281474976710656] (~[21.566332, 21.566332]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[145526791161399512881/4611686018427387904, 291053582322852732515/9223372036854775808] (~[31.556093, 31.556093]))  [assumptions=38, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=21, ontology=2]
