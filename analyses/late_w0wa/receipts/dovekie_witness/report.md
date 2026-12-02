# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f3f7b533c41216022a0aa14c2564501b8147e5deec19468e9663bc4a37fe44cb`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `3439e2d88020b505138994076b5ca85b761d65db250e6b0d11f1db0ba5044b6b`
- Inputs SHA-256: `c478c2efff14b4d4c3aba0dd524b66e36680b2cda370d665f2f9d81991057a48`
- Body SHA-256: `0092d06e627fc2802b88f444943c98d4831993b59de0447363713460ab26be51`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=14, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=20, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[3035191426462005/140737488355328, 6070382852925649/281474976710656] (~[21.566332, 21.566332]))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[291053658200968339949/9223372036854775808, 582107316402044093403/18446744073709551616] (~[31.556101, 31.556101]))  [assumptions=52, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=19, ontology=2]
