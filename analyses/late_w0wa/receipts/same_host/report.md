# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-fa9d077e3fecfbcc4e15f3c1f2926ea05d1ffd5d3a9200a0059b3bbcd3ee222d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `57bb75dc4d88c006be0eec5701348ae0b43c82438dcc7ffd467cedc5f275efec`
- Inputs SHA-256: `9155e54aac5692e68dc4de905aa3ae892b337cc560f3e06802ce9eadc85e703f`
- Body SHA-256: `9f65c0e737edafba98dada363a497b4b44bc933ab94bcd42d1121534b20f4609`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
