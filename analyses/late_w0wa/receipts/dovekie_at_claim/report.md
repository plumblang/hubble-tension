# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-954a6af3821eedc4a9b99abb914c57b91b0c24babfb19d7cfa9811dec482f412`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `c7d631f29a8db4fd472899c767710ce3b6c43f016aefc6de40fb63c6bd9ecd73`
- Inputs SHA-256: `27ef728f9101bb0010befc8e2bdbbdeb7a32ac4bf8f650806d6273508f631c3c`
- Body SHA-256: `571be0cad6ea29bbf94efda999333414f23fe74ce7b3f86b239c1123ec8c15a3`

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

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[571312925078907696931/18446744073709551616, 571312925079011833637/18446744073709551616] (~[30.970936, 30.970936]))  [assumptions=38, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
