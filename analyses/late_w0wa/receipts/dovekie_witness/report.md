# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a125d7fc1b539f066101dbd521429d7f3866333b808c1a2d88c5341c398b11da`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `45928f2aeafc0a97f384f5aeedfad0bb31da1b9c35c621aa7315288a5584fffd`
- Inputs SHA-256: `9086f9b2c276eaeb6e96ecb0dd0e3bca959d7a9166fe8e6501bd98eeb574bc53`
- Body SHA-256: `046c7b40254c7648fe851bc6ed0ebcf7d17a1b26906d2ddc9f3b20f836a05cc0`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=10, price=14
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=18, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[3035191426462005/140737488355328, 6070382852925649/281474976710656] (~[21.566332, 21.566332]))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[291053658200968339949/9223372036854775808, 582107316402044093403/18446744073709551616] (~[31.556101, 31.556101]))  [assumptions=50, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=16, ontology=1]
