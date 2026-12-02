# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e42bef5631f19f999420b94fe4249666dc18b7e95ab53cc4f8dc724bc96e29b4`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `504d520a7baa38e6604cf07a2e91ea532071abf6e11d884233a16c83d8242057`
- Inputs SHA-256: `a0805d4082851981d70ef294e116ac6f5da37f4d6397470cc4c62a0d8610be3c`
- Body SHA-256: `baeb8d8a92325a7c82633ffdec31bf2622d1f4083158a055e9d8d208b898b2fa`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
