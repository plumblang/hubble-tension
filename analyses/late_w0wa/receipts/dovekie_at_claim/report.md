# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e29ad33a1bcc59a1cf4d8b76c8da04b93df1319b01cd44a00da4db067b6c52ff`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `e7631fe489e6a0462df3fa0ef61d6e9daa00c61504fac2661e717888eddc4f0b`
- Inputs SHA-256: `0d8f905f53a54e60ae55f96f126019f8bc0c124c45ea0afff9237f2db953be0c`
- Body SHA-256: `067046d64cf82de925b744a543cca70475209886f14c20a6e15f3053e27caf35`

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

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[571312925078907696931/18446744073709551616, 571312925079011833637/18446744073709551616] (~[30.970936, 30.970936]))  [assumptions=36, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
